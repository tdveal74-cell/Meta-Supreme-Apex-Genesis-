"""Durable application coordinator for DEVON Agent Runtime."""

from __future__ import annotations

import asyncio
import inspect
import os
import secrets
import socket
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.api.v1.devon import _queue as approvals
from app.api.v1.operator import _bridge as operator_bridge
from app.db.session import AsyncSessionLocal
from app.services.agent_effect_receipts import EffectReceiptRepository
from app.services.agent_runtime_persistence import (
    AgentLearningRepository,
    AgentTaskExecutionClaim,
    AgentTaskRepository,
    AmbiguousEffectRefusal,
    TaskExecutionLeaseLost,
)
from app.services.devon_browser import DevonBrowserAdapter
from app.services.editforge_client import (
    EditForgeClient,
    EditForgeConfig,
    read_editforge_status,
)
from app.services.hermes_expansion_persistence import HermesExpansionRepository
from app.services.intelligence import get_provider, get_vision_provider
from app.services.leased_effect_recorder import LeasedEffectRecorder
from app.services.runtime_evidence import RuntimeEvidenceRepository
from app.services.soul import get_soul_layer
from app.services.subagent_links import SubagentLinkRepository
from services.agent_benchmarks import fingerprint
from services.agent_runtime.contracts import (
    COUNCIL_TOOL_NAME,
    AgentTask,
    AmbiguousOutcome,
    PlanStep,
    TaskState,
    ToolCall,
)
from services.agent_runtime.effect_recorder import EffectRecorder
from services.agent_runtime.expansion import new_subagent_spec
from services.agent_runtime.expansion_tools import ExpansionToolAdapter
from services.agent_runtime.learning_loop import draft_skill_proposal_from_task
from services.agent_runtime.planner import LLMPlanner, StaticPlanner
from services.agent_runtime.runtime import AgentRuntime, soul_recall_payload
from services.agent_runtime.store import InMemoryAgentTaskStore
from services.agent_runtime.tools import ToolRegistry
from services.agent_runtime.verification import validate_requirements
from services.agents.registry import list_agent_slugs
from services.browser.agent_adapter import BrowserCapabilityAdapter
from services.browser.http_fetcher import maybe_live_fetcher
from services.code_worker.agent_adapter import CodeWorkerCapabilityAdapter
from services.code_worker.client import CodeWorkerClient
from services.editforge.agent_adapter import EditForgeCapabilityAdapter
from services.editforge.estate_handoff import render_handoff, retry_handoff
from services.github.agent_adapter import GitHubCapabilityAdapter
from services.github.client import GitHubRESTClient
from services.intelligence.council_adapter import CouncilCapabilityAdapter
from services.n8n_actions import estate_intake
from services.n8n_actions.agent_adapter import N8NActionCapabilityAdapter
from services.n8n_actions.client import N8NActionClient
from services.notion.agent_adapter import NotionCapabilityAdapter
from services.notion.client import NotionRESTClient
from services.operator.agent_adapter import OperatorCapabilityAdapter
from services.vision.agent_adapter import VisionAdapter

RESERVED_CHILD_CONTEXT_KEYS = frozenset({"parent_task_id", "subagent_id", "max_steps", "owner_id"})

github_client = GitHubRESTClient()
notion_client = NotionRESTClient()
n8n_action_client = N8NActionClient()
code_worker_client = CodeWorkerClient()
expansion_repo = HermesExpansionRepository()
subagent_links = SubagentLinkRepository()


async def _write_schedule(*, owner_id, goal, run_at, context):
    """The runtime scheduler writes the table the HTTP routes read."""
    async with AsyncSessionLocal() as session:
        item = await expansion_repo.create_schedule(
            session, owner_id=owner_id, goal=goal, run_at=run_at, context=context
        )
        await session.commit()
        return item


async def _write_skill_proposal(*, owner_id, proposal):
    """Same table and same goal-slug dedupe as the auto-propose path."""
    async with AsyncSessionLocal() as session:
        if await expansion_repo.has_skill_proposal_named(
            session, owner_id=owner_id, name=proposal.name
        ):
            raise ValueError(
                f"a skill proposal named {proposal.name!r} already exists for this "
                "owner; decide it before drafting another"
            )
        saved = await expansion_repo.save_skill_proposal(
            session, owner_id=owner_id, proposal=proposal
        )
        await session.commit()
        return saved


async def _write_subagent(*, owner_id, parent_task_id, goal, max_steps, inherit_context_keys):
    """Same durable child task and parent-child link as POST /agent-expansion/subagents."""
    async with AsyncSessionLocal() as session:
        child = await agent_tasks_service.spawn_subagent_task(
            session,
            owner_id=owner_id,
            parent_task_id=parent_task_id,
            goal=goal,
            max_steps=max_steps,
            inherit_context_keys=inherit_context_keys,
        )
        await session.commit()
        return child.to_dict()


async def _call_subagent(
    *, owner_id, parent_task_id, goal, max_steps, inherit_context_keys, max_depth
):
    """Spawn a durable child, run it now until it would need a ruling, return it.

    The child is the same row runtime.spawn_subagent writes, so it shows in
    GET /agent-expansion/subagents. It runs with stop_before_approval, so it
    takes no write and raises no card from inside the parent's step.
    """
    async with AsyncSessionLocal() as session:
        depth = 0
        cursor = parent_task_id
        while cursor:
            node = await agent_tasks_service.get_task(
                session, owner_id=owner_id, task_id=cursor
            )
            if node is None:
                break
            cursor = str(node.context.get("parent_task_id") or "")
            if cursor:
                depth += 1
        if depth + 1 > max_depth:
            raise ValueError(
                f"subagent chain would be {depth + 1} deep; the limit is {max_depth}"
            )
    child = await _write_subagent(
        owner_id=owner_id,
        parent_task_id=parent_task_id,
        goal=goal,
        max_steps=max_steps,
        inherit_context_keys=inherit_context_keys,
    )
    async with AsyncSessionLocal() as session:
        outcome = await agent_tasks_service.run_until_blocked(
            session,
            owner_id=owner_id,
            task_id=str(child["task_id"]),
            max_steps=max_steps,
            stop_before_approval=True,
        )
    result = dict(outcome.result)
    result.pop("approval_token", None)
    return result


# Each handler spends its runtime approval binding, then writes through the
# repositories above in its own committed transaction, the way
# LeasedEffectRecorder commits an intent: a worker crash after the write
# leaves the row behind instead of losing an approved effect.
expansion_adapter = ExpansionToolAdapter(
    approvals=approvals,
    schedule_writer=_write_schedule,
    proposal_writer=_write_skill_proposal,
    subagent_writer=_write_subagent,
    subagent_caller=_call_subagent,
)
# The provider resolves at call time, so the mock provider serves CI and the
# live provider serves production through the same adapter instance.
council_adapter = CouncilCapabilityAdapter(get_provider)


def _editforge_client() -> EditForgeClient:
    """Resolve current private EditForge configuration at call time."""
    from app.core.config import settings

    return EditForgeClient(
        EditForgeConfig(
            base_url=settings.EDITFORGE_URL,
            token=settings.EDITFORGE_TOKEN or "",
            timeout_seconds=settings.EDITFORGE_TIMEOUT_SECONDS,
        )
    )


async def _read_live_editforge_status() -> Dict[str, Any]:
    """Bind the runtime tool to the same private config as the HTTP control API."""
    return await read_editforge_status(_editforge_client().config)


async def _execute_editforge(command: Dict[str, Any]) -> Dict[str, Any]:
    return await _editforge_client().execute(command)


async def _read_editforge_execution(
    command_id: str,
    poll: bool,
) -> Dict[str, Any]:
    return await _editforge_client().execution(command_id, poll=poll)


async def _media_handoff(task: AgentTask, step: PlanStep) -> Optional[dict]:
    call = step.tool_call
    scoped_key = task.context.get("estate_work_key")
    if (call.name == "n8n.dispatch" and scoped_key is not None
            and call.arguments.get("action") != "spine.echo" and call.arguments.get("work_key") != scoped_key):
        return estate_intake.held("The plan must carry the same work key as the estate task before dispatch.")
    if call.name == "n8n.dispatch" and estate_intake.is_estate_dispatch(call.arguments):
        try:
            body = estate_intake.intake_body(call.arguments)
        except ValueError as exc:
            return estate_intake.held(str(exc))
        if not _is_estate_owner(task.context.get("owner_id")):
            return estate_intake.held("Have the configured estate owner pick up this key in DEVON intake.")
        if not n8n_action_client.key or n8n_action_client.url != estate_intake.ROUTER_URL:
            return estate_intake.held("Use the existing keyed intake. This app has no confirmed intake connection.", body["idempotency_key"])
    if call.name == "editforge.render":
        intent = call.arguments.get("intent")
        if isinstance(intent, dict):
            handoff = render_handoff(intent, work_key=scoped_key)
            if scoped_key is not None and handoff is None:
                return estate_intake.held("Match the estate task to its owning production workflow before rendering.")
            return handoff
    if call.name == "editforge.control" and str(call.arguments.get("action", "")).strip().lower() == "retry":
        return await retry_handoff(call.arguments.get("command_id"), _read_editforge_execution)
    return None


async def _control_editforge(command_id: str, action: str) -> Dict[str, Any]:
    return await _editforge_client().action(command_id, action)


editforge_adapter = EditForgeCapabilityAdapter(
    _read_live_editforge_status,
    command_writer=_execute_editforge,
    execution_reader=_read_editforge_execution,
    action_writer=_control_editforge,
    approvals=approvals,
)


def _browser_live_fetch_enabled() -> bool:
    return os.getenv("DEVON_BROWSER_LIVE_FETCH", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }


def _auto_skill_propose_enabled() -> bool:
    return os.getenv("DEVON_AUTO_SKILL_PROPOSE", "1").strip().lower() not in {
        "0",
        "false",
        "no",
        "off",
    }


#: What the dock renders verbatim under the queued goals, one string per state.
#:
#: Both name the runner, because the runner is a fact of the image either way.
#: They differ on the only thing that decides whether a recorded goal fires, and
#: the unscheduled one says plainly that nothing does.
_SCHEDULER_DETAIL_UNSCHEDULED = (
    "Scheduled goals are recorded durably. A runner for them exists in this "
    "image: dispatch.py lane 2 calls "
    "app/services/agent_scheduler.materialize_due_agent_schedules, which turns "
    "a due goal into a planned agent task and executes nothing. NOTHING IN THIS "
    "DEPLOYMENT SCHEDULES THAT ENTRYPOINT, so a due goal stays inert until "
    "somebody posts the materialize route above. Whether a cron runs in the "
    "platform is not something this process can see, so it is read from "
    "SCHEDULER_TICK_INSTALLED, which is unset here and defaults to claiming "
    "nothing."
)

_SCHEDULER_DETAIL_SCHEDULED = (
    "Due goals are materialized by the cron entrypoint dispatch.py, one owner "
    "at a time, on that owner's own session and tenant binding, into durable "
    "agent tasks. The runner never executes them: the task it creates is "
    "planned and human gated, and running it is a separate authenticated call "
    "to POST /api/v1/agent-tasks/{task_id}/run. The manual route above does the "
    "same thing on demand for one owner. That the entrypoint is scheduled is "
    "read from SCHEDULER_TICK_INSTALLED, which is an operator statement about "
    "this one deployment rather than something this process can measure; it is "
    "set only after a scheduled tick has been read back from the platform."
)


def _scheduler_tick_installed() -> bool:
    """Whether this deployment schedules dispatch.py.

    Read through `settings` rather than `os.getenv` so the value is the same one
    the rest of the app validated, and read on every call rather than captured at
    import so a test can set it without reloading the module. The import is local
    for the same reason the EDITFORGE one at line 124 is: this module is imported
    by tooling that does not always have a settings environment.
    """
    from app.core.config import settings

    return bool(getattr(settings, "SCHEDULER_TICK_INSTALLED", False))


def _is_estate_owner(owner_id):
    from app.services.n8n_inventory import InventoryAccessError, authorize
    try:
        authorize(owner_id, os.environ)
    except InventoryAccessError:
        return False
    return True


def build_tool_registry() -> ToolRegistry:
    registry = ToolRegistry()
    OperatorCapabilityAdapter(operator_bridge, approvals).register(registry)
    GitHubCapabilityAdapter(github_client, approvals).register(registry)
    NotionCapabilityAdapter(notion_client, approvals).register(registry)
    N8NActionCapabilityAdapter(n8n_action_client, approvals, estate_owner=_is_estate_owner).register(registry)
    CodeWorkerCapabilityAdapter(code_worker_client, approvals).register(registry)
    BrowserCapabilityAdapter(
        approvals,
        fetcher=maybe_live_fetcher(_browser_live_fetch_enabled()),
    ).register(registry)
    editforge_adapter.register(registry)
    expansion_adapter.register(registry)
    council_adapter.register(registry)
    VisionAdapter(approvals, provider_factory=get_vision_provider).register(registry)
    if os.getenv("DEVON_PRIVATE_BROWSER_ENABLED", "0") == "1":
        DevonBrowserAdapter(
            approvals=approvals,
            owner_id=os.getenv("DEVON_BROWSER_SESSION_OWNER_ID", ""),
            key=os.getenv("DEVON_BROWSER_SESSION_KEY", ""),
            allowed_hosts=tuple(filter(None, os.getenv("DEVON_BROWSER_ALLOWED_HOSTS", "").split(","))),
            network_policy=os.getenv("DEVON_BROWSER_NETWORK_POLICY", "deny-all-v1"),
            enabled=True,
        ).register(registry)
    return registry


def _lease_seconds() -> int:
    raw = os.getenv("DEVON_AGENT_TASK_LEASE_SECONDS", "120").strip()
    try:
        value = int(raw)
    except ValueError as exp:
        raise ValueError("DEVON_AGENT_TASK_LEASE_SECONDS must be an integer") from exp
    return max(15, min(value, 3600))


@dataclass(frozen=True)
class TaskRunOutcome:
    result: Dict[str, Any]
    idempotency_key: str
    replayed: bool


class DurableAgentTaskService:
    """Persist task transitions and fence execution across API workers."""

    def __init__(self) -> None:
        self.tasks = AgentTaskRepository()
        self.learning = AgentLearningRepository()
        self.effects = EffectReceiptRepository()
        self.evidence = RuntimeEvidenceRepository()
        self.expansion = expansion_repo
        self.subagent_links = subagent_links
        self.worker_id = (
            f"{socket.gethostname()}:{os.getpid()}:{secrets.token_hex(4)}"
        )

    async def create_task(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        goal: str,
        context: Optional[Dict[str, Any]] = None,
        project_id: Optional[str] = None,
        planned_steps: Optional[Sequence[Dict[str, Any]]] = None,
        verification_requirements: Optional[List[Dict[str, Any]]] = None,
        task_family: str = "unspecified",
    ) -> AgentTask:
        clean_goal = (goal or "").strip()
        if not clean_goal:
            raise ValueError("agent goal is empty")

        tools = build_tool_registry()
        merged_context = dict(context or {})
        # The owner rides in the task context so the runtime can stamp it on
        # every approval card it raises; the API scopes list and decide by it.
        merged_context["owner_id"] = owner_id
        if project_id:
            merged_context["project_id"] = project_id
        merged_context["devon_learning"] = await self.learning.context_for(
            db,
            owner_id=owner_id,
            goal=clean_goal,
            project_id=project_id,
        )
        # get_soul_layer() is None unless SOUL_RECALL_ENABLED and
        # PINECONE_API_KEY are both set, so recall is inert by default; when
        # live, a provider failure lands in the payload's errors and planning
        # proceeds exactly as it would without recall.
        soul = get_soul_layer()
        if soul is not None:
            merged_context["soul_recall"] = await soul_recall_payload(
                soul, clean_goal
            )

        if planned_steps is not None:
            steps = self._steps_from_payload(planned_steps)
            planner = StaticPlanner(steps)
        else:
            planner = LLMPlanner(get_provider())

        plan = await planner.plan(clean_goal, merged_context, tools)
        requirements = validate_requirements(verification_requirements or [], {s.step_id for s in plan.steps})
        provider = None if planned_steps is not None else get_provider()
        skills = merged_context.get("devon_learning", {}).get("skills", [])
        merged_context["_runtime_profile"] = {
            "route_version": "explicit-plan-v1" if provider is None else "planner:" + str(provider.name),
            "model_version": "none" if provider is None else "configured:" + str(provider.default_model),
            "prompt_version": fingerprint({"source": inspect.getsource(LLMPlanner)}),
            "skill_version": fingerprint({"skills": skills}),
            "config_fingerprint": fingerprint({"tools": tools.describe(), "requirements": requirements}),
            "task_family": task_family,
            "input_context_hash": fingerprint({k: v for k, v in merged_context.items() if k != "_runtime_profile"}),
        }
        task = AgentTask(
            task_id=f"TASK-{secrets.token_hex(6).upper()}",
            goal=clean_goal,
            context=merged_context,
            plan=plan,
            verification_requirements=requirements,
        )
        await self.tasks.save(
            db,
            owner_id=owner_id,
            task=task,
            project_id=project_id,
        )
        return task

    async def spawn_subagent_task(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        parent_task_id: str,
        goal: str,
        max_steps: int = 8,
        inherit_context_keys: Optional[Sequence[str]] = None,
    ) -> AgentTask:
        """Create a durable child task under a parent. Does not auto-run."""
        parent = await self.get_task(db, owner_id=owner_id, task_id=parent_task_id)
        if parent is None:
            raise KeyError(f"unknown parent task: {parent_task_id}")
        spec = new_subagent_spec(
            parent_task_id=parent_task_id,
            goal=goal,
            max_steps=max_steps,
            inherit_context_keys=inherit_context_keys or (),
        )
        child_context: Dict[str, Any] = {
            "parent_task_id": parent_task_id,
            "subagent_id": spec.subagent_id,
            "max_steps": spec.max_steps,
        }
        for key in spec.inherit_context_keys:
            # The link keys are the child's own. A model that inherited
            # parent_task_id from the parent would record the grandparent as its
            # parent and skip a level of the depth count (critic, 2026-10-24).
            if key in RESERVED_CHILD_CONTEXT_KEYS:
                continue
            if key in parent.context:
                child_context[key] = parent.context[key]
        project_id = self._project_id(parent)
        child = await self.create_task(
            db,
            owner_id=owner_id,
            goal=spec.goal,
            context=child_context,
            project_id=project_id,
        )
        await self.subagent_links.link(
            db,
            owner_id=owner_id,
            parent_task_id=parent_task_id,
            child_task_id=child.task_id,
            subagent_id=spec.subagent_id,
        )
        return child

    async def list_subagent_tasks(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        parent_task_id: str,
        limit: int = 50,
    ) -> List[AgentTask]:
        child_ids = await self.subagent_links.list_child_ids(
            db,
            owner_id=owner_id,
            parent_task_id=parent_task_id,
            limit=limit,
        )
        out: List[AgentTask] = []
        for child_id in child_ids:
            task = await self.tasks.get_owned(
                db, owner_id=owner_id, task_id=child_id
            )
            if task is not None:
                out.append(task)
        if out:
            return out
        # Fallback for pre-link children that only stored parent_task_id in context.
        tasks = await self.tasks.list_owned(
            db, owner_id=owner_id, limit=max(limit, 100), offset=0
        )
        return [
            task
            for task in tasks
            if str(task.context.get("parent_task_id") or "") == parent_task_id
        ][:limit]

    async def materialize_due_schedules(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
    ) -> List[Dict[str, Any]]:
        """Turn due schedules into durable agent tasks. Does not auto-run effects."""
        due = await self.expansion.due_schedules(db, owner_id=owner_id)
        created: List[Dict[str, Any]] = []
        for item in due:
            if item.task_id:
                continue
            task = await self.create_task(
                db,
                owner_id=owner_id,
                goal=item.goal,
                context={
                    **dict(item.context),
                    "schedule_id": item.schedule_id,
                    "scheduled": True,
                },
            )
            linked = await self.expansion.attach_task(
                db,
                owner_id=owner_id,
                schedule_id=item.schedule_id,
                task_id=task.task_id,
            )
            created.append(
                {
                    "schedule": linked.to_dict(),
                    "task": task.to_dict(),
                }
            )
        return created

    async def get_task(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        task_id: str,
    ) -> Optional[AgentTask]:
        return await self.tasks.get_owned(db, owner_id=owner_id, task_id=task_id)

    async def list_tasks(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        limit: int = 50,
        offset: int = 0,
    ) -> List[AgentTask]:
        return await self.tasks.list_owned(
            db,
            owner_id=owner_id,
            limit=limit,
            offset=offset,
        )

    async def run_until_blocked(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        task_id: str,
        max_steps: int = 20,
        idempotency_key: Optional[str] = None,
        stop_before_approval: bool = False,
    ) -> TaskRunOutcome:
        key = self._normalize_idempotency_key(idempotency_key)

        lease_seconds = _lease_seconds()
        claim = await self.tasks.acquire_execution(
            db,
            owner_id=owner_id,
            task_id=task_id,
            idempotency_key=key,
            max_steps=max_steps,
            lease_owner=self.worker_id,
            lease_seconds=lease_seconds,
        )
        if claim.replay_result is not None:
            return TaskRunOutcome(
                result=dict(claim.replay_result),
                idempotency_key=key,
                replayed=True,
            )
        if claim.task is None or claim.lease_token is None:
            raise TaskExecutionLeaseLost("execution claim is missing its fenced task state")

        await db.commit()

        stop_heartbeat = asyncio.Event()
        lease_lost = asyncio.Event()
        heartbeat = asyncio.create_task(
            self._heartbeat_execution_lease(
                stop=stop_heartbeat,
                lost=lease_lost,
                owner_id=owner_id,
                task_id=task_id,
                run_id=claim.run_id,
                lease_token=claim.lease_token,
                lease_seconds=lease_seconds,
            )
        )
        try:
            # The orphan check runs only now, with the lease in hand and
            # inside the failure path that releases it. Every intent and
            # receipt write is fenced by the live lease token and generation,
            # so while this worker holds the lease no other worker can be
            # between an intent and its receipt: a receipt-less intent
            # belongs to a generation that lost its lease, and the refusal
            # is real. Checked before the lease, a healthy in-flight effect
            # on another worker read as an orphan, the task row was
            # clobbered by an unfenced write, and the caller saw
            # ambiguous_external_effect where TaskExecutionBusy was the
            # truth (audit H7). An error in the check itself now lands in
            # the except below, which closes the run row and releases the
            # lease instead of leaving the task busy until expiry.
            orphans = await self.effects.find_orphan_intents(
                db, owner_id=owner_id, task_id=task_id
            )
            if orphans:
                await self._park_orphaned_task(
                    db, owner_id=owner_id, claim=claim, orphan=orphans[0]
                )
            recorder = LeasedEffectRecorder(
                db=db,
                owner_id=owner_id,
                lease_token=claim.lease_token,
                execution_generation=claim.execution_generation,
                repository=self.effects,
                session_factory=AsyncSessionLocal,
            )
            async def record_result(**kwargs):
                return await self.evidence.record_result(
                    db, owner_id=owner_id, lease_token=claim.lease_token,
                    generation=claim.execution_generation, **kwargs)

            async def cancellation_check():
                # Read in a fresh transaction: the executing session may have
                # uncommitted evidence, and must not hide another worker's stop.
                async with AsyncSessionLocal() as cancellation_db:
                    return await self.expansion.cancellation_reason(
                        cancellation_db, owner_id=owner_id, task_id=task_id
                    )

            started = time.perf_counter()
            runtime = self._runtime_for(
                claim.task,
                effect_recorder=recorder,
                effect_idempotency_key=key,
                result_recorder=record_result,
                cancellation_check=cancellation_check,
            )
            result = await runtime.run_until_blocked(
                claim.task.task_id,
                max_steps=max_steps,
                stop_before_approval=stop_before_approval,
            )
            await self._stop_heartbeat(stop_heartbeat, heartbeat)
            if lease_lost.is_set():
                raise TaskExecutionLeaseLost(
                    "agent task lease renewal failed; stale result was not committed"
                )
            await self.evidence.verify(
                db, owner_id=owner_id, lease_token=claim.lease_token,
                generation=claim.execution_generation, task=result.task, max_steps=max_steps,
                latency_ms=(time.perf_counter() - started) * 1000)
            payload = result.to_dict()
            # The drafted proposal must enter the payload before the run ledger
            # stores it, or an idempotent replay would differ from the original
            # response by exactly this key.
            if (
                result.task.state is TaskState.COMPLETED
                and _auto_skill_propose_enabled()
            ):
                proposal = draft_skill_proposal_from_task(result.task)
                if proposal is not None and not await self.expansion.has_skill_proposal_named(
                    db, owner_id=owner_id, name=proposal.name
                ):
                    await self.expansion.save_skill_proposal(
                        db, owner_id=owner_id, proposal=proposal
                    )
                    payload["skill_proposal"] = proposal.to_dict()
            await self.tasks.complete_execution(
                db,
                owner_id=owner_id,
                run_id=claim.run_id,
                lease_token=claim.lease_token,
                task=result.task,
                result_payload=payload,
                project_id=self._project_id(result.task),
            )
            if result.task.done:
                await self.expansion.mark_from_task_outcome(
                    db,
                    owner_id=owner_id,
                    task_id=result.task.task_id,
                    completed=result.task.state is TaskState.COMPLETED,
                    failure_reason=result.task.failure_reason or "",
                )
            await db.commit()
            return TaskRunOutcome(
                result=payload,
                idempotency_key=key,
                replayed=False,
            )
        except Exception as exc:
            await self._stop_heartbeat(stop_heartbeat, heartbeat)
            await db.rollback()
            try:
                await self.tasks.fail_execution(
                    db,
                    owner_id=owner_id,
                    task_id=task_id,
                    run_id=claim.run_id,
                    lease_token=claim.lease_token,
                    error=str(exc),
                )
                await self.expansion.mark_from_task_outcome(
                    db,
                    owner_id=owner_id,
                    task_id=task_id,
                    completed=False,
                    failure_reason=str(exc),
                )
                await db.commit()
            except Exception:
                await db.rollback()
            raise

    async def _park_orphaned_task(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        claim: AgentTaskExecutionClaim,
        orphan: AmbiguousOutcome,
    ) -> None:
        """Mark the task failed under the lease this worker holds, then refuse.

        The task write is fenced on the lease token, so a lease that expired
        between the claim and this write changes nothing and the refusal is
        reported as a lost lease instead. The caller's failure path closes
        the run row with the refusal and releases the lease, so the same
        idempotency key replays the refusal instead of re-running.
        """
        task = claim.task
        detail = (
            f"ambiguous_external_effect: {orphan.detail} "
            f"(intent_id={orphan.intent.intent_id})"
        )
        if task is not None and not task.done and claim.lease_token is not None:
            task.state = TaskState.FAILED
            task.failure_reason = orphan.reason
            task.touch()
            parked = await self.tasks.park_if_leased(
                db,
                owner_id=owner_id,
                task=task,
                lease_token=claim.lease_token,
                project_id=self._project_id(task),
            )
            if not parked:
                raise TaskExecutionLeaseLost(
                    "agent task lease was lost before the orphan refusal was recorded"
                )
            await db.commit()
        raise AmbiguousEffectRefusal(detail)

    async def cancel(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        task_id: str,
        reason: str,
    ) -> AgentTask:
        task = await self._required_for_mutation(
            db,
            owner_id=owner_id,
            task_id=task_id,
        )
        runtime = self._runtime_for(task)
        cancelled = runtime.cancel(task.task_id, reason=reason)
        await self.tasks.save(
            db,
            owner_id=owner_id,
            task=cancelled,
            project_id=self._project_id(cancelled),
        )
        return cancelled

    async def rollback(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        task_id: str,
        checkpoint_id: str,
    ) -> AgentTask:
        task = await self._required_for_mutation(
            db,
            owner_id=owner_id,
            task_id=task_id,
        )
        runtime = self._runtime_for(task)
        rewound = runtime.rollback_agent_state(task.task_id, checkpoint_id)
        await self.tasks.save(
            db,
            owner_id=owner_id,
            task=rewound,
            project_id=self._project_id(rewound),
        )
        return rewound

    async def delete_task(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        task_id: str,
    ) -> bool:
        return await self.tasks.delete_owned(db, owner_id=owner_id, task_id=task_id)

    def tool_catalog(self) -> Dict[str, object]:
        return {
            "tools": build_tool_registry().describe(),
            "operator": {
                "enabled": operator_bridge.enabled,
                "configured": operator_bridge.configured,
                "root": str(operator_bridge.root),
                "cwd_confinement_is_os_sandbox": False,
            },
            "github": {
                "configured": github_client.configured,
                "allowed_repositories": github_client.allowed_repositories,
                "api_url": github_client.base_url,
                "token_exposed": False,
            },
            "browser": {
                "enabled": True,
                "allowlisted_fetch": True,
                "live_fetch": _browser_live_fetch_enabled(),
                "navigate_requires_approval": True,
            },
            "council": {
                "enabled": True,
                "tool": COUNCIL_TOOL_NAME,
                "read_only": True,
                "agents": list_agent_slugs(),
                "observation_reaches_approval_cards": True,
            },
            "expansion": {
                "subagents": True,
                "durable_subagent_links": True,
                # Recording a goal for later, being able to run one, and
                # actually having something run one are THREE facts, and this
                # key has now claimed each of the wrong ones in turn.
                #
                # It read a bare True until 2026-09-10 and
                # apps/web/components/command-center/CapabilityDock.tsx lit a
                # green Scheduler light from it directly above the rows that
                # would never fire. It was corrected to False that same day,
                # which was honest and left the capability missing.
                #
                # A RUNNER LANDED later on 2026-09-10. dispatch.py, the cron
                # entrypoint the API image already ships
                # (infrastructure/docker/Dockerfile.api:30), now runs two lanes.
                # Lane 1 is app/services/dispatcher.dispatch_due over Workflow
                # rows, unchanged. Lane 2 is
                # app/services/agent_scheduler.materialize_due_agent_schedules,
                # which enumerates the owners holding a due agent_schedules row
                # and calls materialize_due_schedules (line 361 of this file)
                # once per owner, on that owner's own session and under that
                # owner's tenant binding. It creates tasks and runs none:
                # create_task plans and saves, and run_until_blocked is a
                # different method reachable only from
                # POST /api/v1/agent-tasks/{task_id}/run, so a materialized goal
                # is still human gated before anything executes.
                #
                # AND THAT IS STILL NOT THE CLAIM THE DOCK LIGHTS. The first
                # version of these keys flipped straight back to True on the
                # strength of the runner existing, and an adversary caught it
                # before it merged: the live Railway project held exactly three
                # services (api, presence, Postgres), no cron or job service, a
                # long running uvicorn container up since 03:14:30Z, and zero
                # log lines mentioning dispatch over two hours against a
                # documented per minute schedule. A runner in the image that
                # nothing schedules fires nothing, and the tile would have gone
                # green over goals that still could not run.
                #
                # So the two facts are reported apart. `runner` names the module
                # and is coupled by test_devon_scheduler_honesty.py to the real
                # call graph, read with ast. `runs_goals` and the plain
                # `scheduler` flag follow SCHEDULER_TICK_INSTALLED, which is an
                # operator statement about ONE deployment, defaults False, and is
                # set only after a scheduled tick has been read back from the
                # platform. Understating is the safe direction and it is the one
                # this code takes.
                "scheduler": _scheduler_tick_installed(),
                "scheduler_status": {
                    "records_goals": True,
                    "runs_goals": _scheduler_tick_installed(),
                    # Measured from the repository rather than from the
                    # deployment: the module is on disk and dispatch.py calls
                    # it. test_devon_agent_scheduler_runner.py asserts all three
                    # of those, and test_devon_scheduler_honesty.py couples this
                    # key to the ast call graph in both directions.
                    "runner": (
                        "dispatch.py lane 2, "
                        "app/services/agent_scheduler."
                        "materialize_due_agent_schedules"
                    ),
                    "runner_in_image": True,
                    "tick_scheduled_in_this_deployment": (
                        _scheduler_tick_installed()
                    ),
                    "materialize_route": (
                        "POST /api/v1/agent-expansion/schedules/materialize"
                    ),
                    "detail": (
                        _SCHEDULER_DETAIL_SCHEDULED
                        if _scheduler_tick_installed()
                        else _SCHEDULER_DETAIL_UNSCHEDULED
                    ),
                },
                "skill_proposals": True,
                "skill_promotion_requires_human": True,
                "materialize_due_schedules": True,
                "runtime_tools_durable": expansion_adapter.durable,
                "auto_skill_propose_on_success": _auto_skill_propose_enabled(),
            },
            "execution": {
                "shared_task_leases": True,
                "fencing_tokens": True,
                "idempotency_ledger": True,
                "lease_seconds": _lease_seconds(),
                "crash_atomic_external_effects": False,
                "effect_receipts": True,
            },
        }

    async def _required(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        task_id: str,
    ) -> AgentTask:
        task = await self.get_task(db, owner_id=owner_id, task_id=task_id)
        if task is None:
            raise KeyError(f"unknown agent task: {task_id}")
        return task

    async def _required_for_mutation(
        self,
        db: AsyncSession,
        *,
        owner_id: str,
        task_id: str,
    ) -> AgentTask:
        task = await self.tasks.get_owned_for_mutation(
            db,
            owner_id=owner_id,
            task_id=task_id,
        )
        if task is None:
            raise KeyError(f"unknown agent task: {task_id}")
        return task

    async def _heartbeat_execution_lease(
        self,
        *,
        stop: asyncio.Event,
        lost: asyncio.Event,
        owner_id: str,
        task_id: str,
        run_id: str,
        lease_token: str,
        lease_seconds: int,
    ) -> None:
        interval = max(5.0, lease_seconds / 3)
        while True:
            try:
                await asyncio.wait_for(stop.wait(), timeout=interval)
                return
            except TimeoutError:
                pass
            try:
                async with AsyncSessionLocal() as session:
                    renewed = await self.tasks.renew_execution(
                        session,
                        owner_id=owner_id,
                        task_id=task_id,
                        run_id=run_id,
                        lease_token=lease_token,
                        lease_seconds=lease_seconds,
                    )
                    if renewed:
                        await session.commit()
                    else:
                        await session.rollback()
                        lost.set()
                        return
            except Exception:
                lost.set()
                return

    @staticmethod
    async def _stop_heartbeat(stop: asyncio.Event, heartbeat: asyncio.Task) -> None:
        if heartbeat.done():
            await heartbeat
            return
        stop.set()
        await heartbeat

    @staticmethod
    def _normalize_idempotency_key(value: Optional[str]) -> str:
        if value is None:
            return f"auto-{secrets.token_hex(16)}"
        key = value.strip()
        if not key:
            raise ValueError("Idempotency-Key cannot be empty")
        if len(key) > 200:
            raise ValueError("Idempotency-Key exceeds 200 characters")
        return key

    @staticmethod
    def _runtime_for(
        task: AgentTask,
        *,
        effect_recorder: Optional[EffectRecorder] = None,
        effect_idempotency_key: str = "",
        result_recorder=None,
        cancellation_check=None,
    ) -> AgentRuntime:
        store = InMemoryAgentTaskStore()
        store.put(task)
        planner = StaticPlanner(
            task.plan.steps,
            criteria=task.plan.completion_criteria,
        )
        return AgentRuntime(
            planner=planner,
            tools=build_tool_registry(),
            approvals=approvals,
            store=store,
            effect_recorder=effect_recorder,
            effect_idempotency_key=effect_idempotency_key,
            result_recorder=result_recorder,
            cancellation_check=cancellation_check,
            effect_handoff=_media_handoff,
        )

    @staticmethod
    def _project_id(task: AgentTask) -> Optional[str]:
        value = task.context.get("project_id")
        return str(value) if value else None

    @staticmethod
    def _steps_from_payload(raw_steps: Sequence[Dict[str, Any]]) -> List[PlanStep]:
        if not raw_steps:
            raise ValueError("explicit plan has no steps")
        if len(raw_steps) > 12:
            raise ValueError("explicit plan exceeds 12 steps")
        steps = []
        for index, raw in enumerate(raw_steps, start=1):
            if not isinstance(raw, dict):
                raise ValueError(f"explicit plan step {index} is not an object")
            tool = str(raw.get("tool") or "").strip()
            title = str(raw.get("title") or "").strip()
            arguments = raw.get("arguments") or {}
            if not tool:
                raise ValueError(f"explicit plan step {index} has no tool")
            if not title:
                raise ValueError(f"explicit plan step {index} has no title")
            if not isinstance(arguments, dict):
                raise ValueError(f"explicit plan step {index} arguments are not an object")
            steps.append(
                PlanStep(
                    step_id=f"STEP-{index:02d}",
                    title=title,
                    tool_call=ToolCall(
                        name=tool,
                        arguments=dict(arguments),
                        reason=str(raw.get("reason") or ""),
                        expected_outcome=str(raw.get("expected_outcome") or ""),
                    ),
                )
            )
        return steps


agent_tasks_service = DurableAgentTaskService()
