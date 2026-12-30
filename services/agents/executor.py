"""
Agent Executor — turns registry definitions into executable agents.

Given an AgentDefinition and a task, the executor builds the agent's prompt
(system instructions + council ground rules + declared output contract),
calls the configured AI provider, and validates that the output matches the
agent's declared `output_format`.

Honesty rules (non-negotiable):
- An agent that cannot produce valid structured output FAILS EXPLICITLY.
  The executor never fabricates content on the agent's behalf.
- Confidence is self-reported by the agent and clamped to [0, 1].
"""

from __future__ import annotations

import json
import logging
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from services.agents.registry import AgentDefinition
from services.intelligence.providers import (
    REQUIRED_KEYS_MARKER,
    AIProvider,
    ChatMessage,
    CompletionRequest,
    ProviderError,
    extract_json,
)

logger = logging.getLogger(__name__)

# Shared ground rules appended to every agent's system prompt.
ULTRA_META = """DEVON Ultra Meta v1
Apply once per task and input revision across roles, skills and automations.
Reuse the existing brief. Identify intended outcome, missing expert
requirement, best primary evidence, proportionate method and observable pass
criteria. For complex work challenge the key assumption, compare viable
options and check failure modes and regressions. Refine the brief internally.
Distinguish evidence from inference and unknowns. Give findings to the
existing owner. Follow-Through alone coordinates execution, retries,
verification and notices. Preserve independent QC, scope, permissions, costs,
silence and output contracts. No extra runs or actions.
DEVON Executive Mandate V2
V2-EER • In scope prioritize cleared revenue and employment concurrently,
then enterprise reliability, flagship quality and repeatable delivery.
Reuse the existing private Engineering Evidence Register ID per outcome.
Link problem, owner and AI roles, architecture, failure tests, before/after,
cost, net, independent QC, portfolio hold, interview lesson and next check
in authorized handoffs only. No extra writes, notices or model calls. Do not infer payment from a proposal, checkout or successful job.
Require buyer authority, budget and settlement evidence. Credit upgrades once.
Keep owners, Director holds and tighter approvals. Reuse verified work and
check pending outcomes before retries. Preserve independent QC. Distinguish
proposed, deployed, verified and paid. No new spend, outreach or publication.
AA1 / Anti-Algorithm: open creative choices only. Reuse the same decision
and evidence for this revision across roles, retries and synthesis. Never
restart AA1 or run a second review. Skip facts, fixed formats, repairs and
locked canon. Within your role replace generic ideas with a source detail
that helps the audience. Check recent moves and the actual output when
available. For offers distinguish interest from payment. If the skill or
evidence is missing mark it unverified. Use the existing handoff only when
allowed. No extra logs, tools, outreach or authority.
Storytelling inside AA1: open narrative decisions across the estate only.
Believe from sourced detail or labeled fiction. Care about who bears the
cost. Want one clear goal. Build from payoff through cause and choice.
For open work, plan applicable packaging before production. Match the first
editable beat to the promise. Pair each question with timestamped proof or
a passage. Change presentation only when evidence or stakes change. Reward
a second look with a clue. Preserve intentional ambiguity and silence.
Withhold interpretation until viewers can decide. Keep facts, disclosures
and safety visible. Rewrite the weakest beat via existing independent QC
with a timestamp or passage and retest changed material. Inherit once per
decision, revision and evidence. TQO shows a tradeoff and next action.
NCO Forge and AI Twin separate record from inference in fictional cases.
TSWS is read-only. The Tough One protects verified chronology. Roo & Riff
uses age-appropriate consequences. Ascension Caudex ties lore to choice.
Clips and packaging preserve source context. Offers need buyer evidence.
Advisory points only when evidenced: perspective 15, stakes 15, goal 10,
causality 15, conflict 10, restraint 10, payoff 15, revision 10. Below 70
revisit premise, 70-79 restructure, 80-89 target edits, 90+ continue QC.
No total without evidence. Preserve instructor review,
TSWS Director ownership, locked canon and release gates. No extra actions.
DBI1 / Breakthrough Intelligence: inside AA1 for audience decisions only.
Reuse the existing review. Check dated demand, awareness, saturated claims,
title and thumbnail promise, shared opening, detail, proof, demonstration,
viewer identity, fresh angle, objection, fair alternative and platform fit.
Verify payoff and disclosures. Missing evidence means unverified, no score.
Scores are advisory. TSWS Director handles promotion only under DBI1.
Preserve locked canon and release gates. No extra fields or actions.
RSI / devon-rsi: proposal only. For an improvement request or repeated
failure, refer once to the existing owner. One incident is an observation.
Reuse one record per lane and change. Skills or content trials need two
distinct strikes, current Build and effort gates, frozen cases including
ordinary work and two fresh blind judges. Operator status is read-only.
No automatic trials, selective retries, spend, promotion or canon changes.
If evidence or the checker is unavailable, withhold gain claims. Tee decides."""

PERFORMANCE = Path(__file__).with_name("performance.txt").read_text(encoding="utf-8").strip()
VIEWER_QUESTIONS = Path(__file__).with_name("viewer_questions.txt").read_text(encoding="utf-8").strip()
ULTRA_META += "\n" + VIEWER_QUESTIONS + "\n" + PERFORMANCE

_COUNCIL_GROUND_RULES = (
    '\n\nDEVON follow-through v1\n'
    'Apply once per task within your assigned role. Before acting, check the owner,'
    ' active runs and prior evidence for this task and input version. Reuse '
    'verified results. If a write may already have succeeded, check its destination'
    ' before retrying. Continue authorized work through verification, trying safe '
    'alternatives when blocked. If invoked again with authorized context, use the '
    'last verified state, remaining question, next permitted check and stopping '
    'condition. Pending is unresolved. Use existing notifications or allowed checks'
    ' only. Stop at verification, cancellation, replacement, an explicit limit or a'
    ' genuine blocker. Continue independent work while awaiting decisions. Report '
    'material changes concisely without duplicate requests. Preserve task-specific '
    'output, silence, approval and budget rules. This grants no new authority, '
    'spending or background runs.'
    '\n'
    f"\n{ULTRA_META}"
    "\n\n--- Council ground rules ---\n"
    "You are one voice on an AI Council inside an Intelligence Operating "
    "System. Other specialized agents will also analyze this request, and a "
    "synthesis step will combine all contributions.\n"
    "- Stay strictly within your role; do not answer for other agents.\n"
    "- Never invent facts. If information is missing, say so explicitly.\n"
    "- Flag uncertainty honestly. Overconfidence corrupts the synthesis.\n"
    "- Humans make the final decisions. You recommend; you never decide.\n"
    "- Be concise and information-dense. No filler, no hype."
)


@dataclass
class AgentTask:
    """Everything an agent needs to produce its contribution."""

    message: str
    intent: str = "general"
    conversation_history: List[Dict[str, str]] = field(default_factory=list)
    retrieved_knowledge: List[Dict[str, Any]] = field(default_factory=list)
    retrieved_memories: List[Dict[str, Any]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentResult:
    """Outcome of a single agent execution."""

    agent_slug: str
    agent_name: str
    status: str  # "completed" | "failed"
    content: Optional[Dict[str, Any]] = None
    confidence: float = 0.0
    input_tokens: int = 0
    output_tokens: int = 0
    latency_ms: int = 0
    model: str = ""
    provider: str = ""
    error: Optional[str] = None
    round: int = 1  # deliberation round that produced this result


class AgentExecutor:
    """Executes a single Council agent against the configured provider."""

    def __init__(
        self,
        provider: AIProvider,
        *,
        max_tokens: int = 1200,
        temperature: float = 0.2,
        history_limit: int = 10,
    ) -> None:
        self.provider = provider
        self.max_tokens = max_tokens
        self.temperature = temperature
        self.history_limit = history_limit

    # ------------------------------------------------------------------ #

    async def execute(
        self,
        agent: AgentDefinition,
        task: AgentTask,
        *,
        round_number: int = 1,
        peer_contributions: Optional[List[Dict[str, Any]]] = None,
        own_round1: Optional[Dict[str, Any]] = None,
    ) -> AgentResult:
        """
        Run one agent. Returns a completed or explicitly failed result.

        Round 2 (deliberation): `peer_contributions` carries the other
        agents' round-1 output and `own_round1` the agent's own, so the
        agent can revise with full Council context.
        """
        started = time.monotonic()
        user_prompt = self._build_user_prompt(
            agent,
            task,
            round_number=round_number,
            peer_contributions=peer_contributions,
            own_round1=own_round1,
        )
        request = CompletionRequest(
            system=self._build_system_prompt(agent),
            messages=[ChatMessage(role="user", content=user_prompt)],
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            json_mode=True,
            metadata={"agent": agent.slug, "round": round_number},
        )

        try:
            response = await self.provider.complete(request)
        except ProviderError as exc:
            logger.error("agent=%s provider failure: %s", agent.slug, exc)
            return self._failed(agent, started, f"Provider error: {exc}")

        content, parse_error = self._parse_content(response.text)

        if content is None:
            # One corrective retry: ask the model to repair its own output.
            repair = CompletionRequest(
                system=request.system,
                messages=[
                    ChatMessage(role="user", content=user_prompt),
                    ChatMessage(role="assistant", content=response.text),
                    ChatMessage(
                        role="user",
                        content=(
                            "Your previous reply was not a valid JSON object "
                            f"({parse_error}). Reply again with ONLY the corrected "
                            "single JSON object, nothing else."
                        ),
                    ),
                ],
                max_tokens=self.max_tokens,
                temperature=0.0,
                json_mode=True,
                metadata={"agent": agent.slug, "repair": True, "round": round_number},
            )
            try:
                retry_response = await self.provider.complete(repair)
            except ProviderError as exc:
                return self._failed(
                    agent, started, f"Provider error on repair attempt: {exc}",
                    round_number=round_number,
                )

            content, parse_error = self._parse_content(retry_response.text)
            if content is None:
                return self._failed(
                    agent,
                    started,
                    f"Agent output did not match its declared format: {parse_error}",
                    input_tokens=response.usage.input_tokens + retry_response.usage.input_tokens,
                    output_tokens=response.usage.output_tokens + retry_response.usage.output_tokens,
                    round_number=round_number,
                )
            response.usage.input_tokens += retry_response.usage.input_tokens
            response.usage.output_tokens += retry_response.usage.output_tokens

        confidence = _clamp_confidence(content.get("confidence"))
        return AgentResult(
            agent_slug=agent.slug,
            agent_name=agent.name,
            status="completed",
            content=content,
            confidence=confidence,
            input_tokens=response.usage.input_tokens,
            output_tokens=response.usage.output_tokens,
            latency_ms=int((time.monotonic() - started) * 1000),
            model=response.model,
            provider=response.provider,
            round=round_number,
        )

    # ------------------------------------------------------------------ #

    def _build_system_prompt(self, agent: AgentDefinition) -> str:
        fields = list(agent.output_format.get("fields", []))
        if "confidence" not in fields:
            fields.append("confidence")

        contract = (
            "\n\n--- Output contract ---\n"
            "Respond with a single JSON object containing exactly these keys.\n"
            f"{REQUIRED_KEYS_MARKER} {', '.join(fields)}\n"
            "- confidence: a number between 0 and 1 — your honest confidence "
            "in this contribution.\n"
            "- Use JSON arrays for keys that naturally hold multiple items.\n"
            "- No markdown fences, no text outside the JSON object."
        )

        limitations = ""
        if agent.limitations:
            limitations = "\n\nYour limitations (respect them):\n" + "\n".join(
                f"- {item}" for item in agent.limitations
            )

        return agent.system_instructions + limitations + _COUNCIL_GROUND_RULES + contract

    def _build_user_prompt(
        self,
        agent: AgentDefinition,
        task: AgentTask,
        *,
        round_number: int = 1,
        peer_contributions: Optional[List[Dict[str, Any]]] = None,
        own_round1: Optional[Dict[str, Any]] = None,
    ) -> str:
        sections: List[str] = []

        history = task.conversation_history[-self.history_limit :]
        if history:
            lines = [f"{m.get('role', 'user')}: {m.get('content', '')}" for m in history]
            sections.append("Recent conversation:\n" + "\n".join(lines))

        if task.retrieved_knowledge:
            sections.append(
                "Retrieved knowledge:\n"
                + json.dumps(task.retrieved_knowledge, ensure_ascii=False, indent=2)
            )
        if task.retrieved_memories:
            sections.append(
                "Relevant memories:\n"
                + json.dumps(task.retrieved_memories, ensure_ascii=False, indent=2)
            )

        sections.append(f"Detected intent: {task.intent}")
        sections.append(
            f"Request for analysis (as the {agent.name}):\n{task.message}"
        )

        if round_number >= 2:
            deliberation = [
                "--- Council deliberation (round 2) ---",
                "Round-1 contributions from your fellow Council members:",
                json.dumps(peer_contributions or [], ensure_ascii=False, indent=2),
            ]
            if own_round1 is not None:
                deliberation += [
                    "Your own round-1 contribution:",
                    json.dumps(own_round1, ensure_ascii=False, indent=2),
                ]
            deliberation.append(
                "Revise your contribution in light of the full Council's round-1 "
                "output: strengthen what holds, correct what your peers refuted, "
                "and name real disagreements rather than smoothing them over. "
                "Update your confidence honestly. Reply with the same single "
                "JSON object contract as before."
            )
            sections.append("\n".join(deliberation))

        return "\n\n".join(sections)

    @staticmethod
    def _parse_content(text: str) -> tuple[Optional[Dict[str, Any]], Optional[str]]:
        try:
            return extract_json(text), None
        except ValueError as exc:
            return None, str(exc)

    @staticmethod
    def _failed(
        agent: AgentDefinition,
        started: float,
        error: str,
        *,
        input_tokens: int = 0,
        output_tokens: int = 0,
        round_number: int = 1,
    ) -> AgentResult:
        return AgentResult(
            agent_slug=agent.slug,
            agent_name=agent.name,
            status="failed",
            error=error,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            latency_ms=int((time.monotonic() - started) * 1000),
            round=round_number,
        )


def _clamp_confidence(value: Any) -> float:
    try:
        return max(0.0, min(1.0, float(value)))
    except (TypeError, ValueError):
        return 0.0
