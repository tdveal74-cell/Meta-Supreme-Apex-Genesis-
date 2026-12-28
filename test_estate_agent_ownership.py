"""Exercise the real app wiring with synthetic studio commands and no live effects."""

import json

import pytest
from fastapi import HTTPException

from app.api.v1 import devon_editforge as http
from app.services.agent_tasks import DurableAgentTaskService
from services.agent_runtime.contracts import AgentPlan, AgentTask, PlanStep, TaskState, ToolCall
from services.agent_runtime.serialization import task_from_dict
from services.editforge.estate_handoff import render_handoff, retry_handoff
from test_devon_editforge_http_lane import draft

HASH = "3" * 64


@pytest.mark.parametrize(
    ("brand", "key", "workflow"),
    [
        ("tqo", f"tqo/row/7/render/{HASH}", "qEkGOUsNyVaRAmm6"),
        ("nco-forge", f"nco/row/7/render/{HASH}", "qEkGOUsNyVaRAmm6"),
        ("tsws", f"tsws/master/EP02/{HASH}", "UoJS8WDZfkVD9AVH"),
        ("tsws", f"tsws/sh070/void/erase/{HASH}/0-7", "eizkWcw9TrJ32d1e"),
    ],
)
async def test_two_distinct_tasks_stop_before_an_effect_or_approval(brand, key, workflow):
    for task_id in ("task-one", "task-two"):
        intent = {
            "property": brand,
            "projectId": "project-private",
            "cutId": "cut-x",
            "output": {"uploadUrl": "secret://upload"},
        }
        step = PlanStep("step-1", "Render", ToolCall("editforge.render", {"intent": intent}))
        task = AgentTask(task_id, "Render", {"estate_work_key": key}, AgentPlan("Render", [step]))
        runtime = DurableAgentTaskService._runtime_for(task)
        for _ in range(2):
            result = await runtime.run_until_blocked(task_id)
            assert result.task.state is TaskState.WAITING_OWNER
            assert result.task.current_step == 0 and result.approval_token is None
            assert result.task.observations == [] and step.approval_request_id is None
            handoff = result.task.owner_handoff
            assert handoff["lookup_key"] == key and handoff["workflow_url"].endswith(workflow)
            assert "secret" not in json.dumps(handoff)
        restored = task_from_dict(task.to_dict())
        assert restored.owner_handoff == task.owner_handoff and not restored.done
        assert restored.to_dict()["outcome"]["plan_finished"] is False


def test_caller_data_cannot_supply_owner_or_final_approval():
    untrusted = {
        "property": "tqo",
        "approval": "Tee",
        "workflow_url": "https://other.invalid",
        "source": {"sha256": HASH},
        "cutId": "cut-secret?token=abcdef",
    }
    reply = render_handoff(untrusted, work_key=f"nco/row/1/render/{HASH}")
    assert reply["workflow_url"].endswith("qEkGOUsNyVaRAmm6")
    assert "lookup_key" not in reply and "cutId" not in reply
    assert render_handoff({"property": "ascension-caudex"}) is None
    task = AgentTask(
        "t",
        "inspect",
        {"final_approval": "Tee"},
        AgentPlan("inspect", []),
        state=TaskState.COMPLETED,
        verification={"verdict": "VERIFIED"},
    )
    assert task.to_dict()["outcome"] == {
        "plan_finished": True,
        "declared_checks": "VERIFIED",
        "final_approval": "unverified",
    }


@pytest.mark.parametrize(
    ("command", "expected"),
    [
        ({"commandId": "real", "property": "ascension-caudex"}, None),
        ({"commandId": "real", "property": "tsws"}, "awaiting_workflow_owner"),
        ({"commandId": "other", "property": "ascension-caudex"}, "owner_unverified"),
        ({}, "owner_unverified"),
    ],
)
async def test_retry_resolves_command_owner_without_polling(command, expected):
    async def read(identifier, poll):
        assert identifier == "real" and poll is False
        return {"execution": {"command": command}}

    reply = await retry_handoff("real", read)
    assert (reply["status"] if reply else None) == expected


async def test_http_authorize_returns_handoff_without_issuing_card():
    body = http.EditDraftBody(
        **{**draft(), "property": "tqo", "estate_work_key": f"tqo/row/22/render/{HASH}"}
    )
    with pytest.raises(HTTPException) as e:
        await http.authorize_edit(body, None)
    assert e.value.status_code == 409
    assert e.value.detail["lookup_key"] == f"tqo/row/22/render/{HASH}"


async def test_provider_read_fails_closed_when_owner_is_unavailable():
    async def unavailable(*_):
        raise RuntimeError("secret upstream response")

    reply = await retry_handoff("cmd-123", unavailable)
    assert reply["status"] == "owner_unverified" and "secret" not in json.dumps(reply)


@pytest.mark.parametrize(
    ("action", "payload"),
    [
        ("drive.draft", {"note": "Exact note for EP03"}),
        (
            "zapier.mcp",
            {"zapier": {"tool": "get_configuration_url", "arguments": {"text": "EP03"}}},
        ),
    ],
)
def test_keyed_intake_preserves_the_approved_action_and_podcast_destination(action, payload):
    from services.n8n_actions.estate_intake import intake_body

    key = f"tsws/EP03/{action}/v023"
    result = intake_body(
        {
            "area": "Podcast",
            "action": action,
            "payload": payload,
            "summary": "Draft the episode brief",
            "work_key": key,
        }
    )
    assert (
        result["idempotency_key"] == key
        and result["area"] == "Podcast"
        and result["payload"] == payload
    )


@pytest.mark.parametrize(
    "change",
    [
        {"action": "airtable.row", "work_key": "tsws/EP03/airtable.row/v23"},
        {
            "action": "zapier.mcp",
            "work_key": "tsws/EP03/zapier.mcp/v23",
            "payload": {"zapier": {"tool": "retired", "arguments": {}}},
        },
        {"work_key": None},
        {"work_key": "tqo/EP03/drive.draft/v23"},
        {"work_key": "tsws/EP03/render/v23"},
        {"summary": "Draft the episode and send it"},
        {"payload": {"note": "clip ", "private": "do not drop"}},
        {"summary": "EP03 " * 70 + "draft"},
    ],
)
def test_intake_holds_unrepresentable_work(change):
    from services.n8n_actions.estate_intake import intake_body

    with pytest.raises(ValueError):
        intake_body(
            dict(
                {
                    "area": "TSWS",
                    "work_key": "tsws/EP03/drive.draft/v23",
                    "action": "drive.draft",
                    "summary": "Draft this episode",
                },
                **change,
            )
        )


@pytest.mark.parametrize(
    ("status", "receipt", "ack"),
    [
        (200, {"filed": True, "intent_id": "01M5JVGEDWVYFKWQ28T3N71QW2"}, True),
        (409, {"held": True, "owner_intent": "01M5JVGEDWVYFKWQ28T3N71QW2"}, True),
        (200, {"filed": True, "intent_id": "bad", "workflow_url": "https://other.invalid"}, False),
        (500, {"filed": True, "intent_id": "01M5JVGEDWVYFKWQ28T3N71QW2"}, False),
    ],
)
async def test_real_agent_intake_runs_only_after_the_bound_owner_grant_then_holds(
    monkeypatch, status, receipt, ack
):
    import httpx

    from app.services import agent_tasks
    from services.devon.approval import ApprovalQueue
    from services.n8n_actions.estate_intake import INTAKE_URL, ROUTER_URL

    owner = "d70ff520-04fb-4218-b8b3-7a183641915f"
    key = "tsws/EP03/drive.draft/v23"
    posts = []

    def handle(request):
        assert str(request.url) == INTAKE_URL
        assert request.headers["x-devon-key"] == "test-key"
        obj = json.loads(request.content)
        assert obj["idempotency_key"] == key and obj["area"] == "Podcast"
        assert "approval" not in obj and obj["actor"]["type"] == "devon"
        posts.append(obj)
        return httpx.Response(status, json=receipt)

    monkeypatch.setenv("N8N_INVENTORY_OWNER_ID", owner)
    monkeypatch.setattr(agent_tasks, "approvals", ApprovalQueue())
    monkeypatch.setattr(agent_tasks.n8n_action_client, "url", ROUTER_URL)
    monkeypatch.setattr(agent_tasks.n8n_action_client, "key", "test-key")
    monkeypatch.setattr(agent_tasks.n8n_action_client, "transport", httpx.MockTransport(handle))
    args = {
        "area": "Podcast",
        "work_key": key,
        "action": "drive.draft",
        "summary": "Draft the EP03 outline",
    }
    for i, account in enumerate(["00000000-1111-2222-3333-444444444444", owner, owner]):
        task_id = f"separate-task-{i}"
        step = PlanStep("step-1", "Draft", ToolCall("n8n.dispatch", args))
        task = AgentTask(task_id, "Draft", {"owner_id": account}, AgentPlan("Draft", [step]))
        runtime = DurableAgentTaskService._runtime_for(task)
        awaiting = await runtime.run_until_blocked(task_id)
        if account != owner:
            assert awaiting.task.state is TaskState.WAITING_OWNER and not posts
            continue
        assert awaiting.task.state is TaskState.WAITING_APPROVAL and len(posts) == i - 1
        agent_tasks.approvals.decide(step.approval_request_id, awaiting.approval_token, "approve")
        reply = await runtime.run_until_blocked(task_id)
        assert reply.task.state is TaskState.WAITING_OWNER and reply.task.current_step == 0
        assert ("intent_id" in reply.task.owner_handoff) is ack
        assert reply.task.owner_handoff["lookup_key"] == key
        assert reply.task.to_dict()["outcome"]["final_approval"] == "unverified"
        assert "test-key" not in json.dumps(reply.task.to_dict())
        assert "other.invalid" not in json.dumps(reply.task.owner_handoff)
        await runtime.run_until_blocked(task_id)
        assert len(posts) == i
        from services.agent_runtime.runtime import AgentRuntimeError

        with pytest.raises(AgentRuntimeError, match="submission may already exist"):
            runtime.rollback_agent_state(task_id, task.checkpoints[0].checkpoint_id)
    assert len(posts) == 2


async def test_retired_estate_writer_cannot_reach_transport(monkeypatch):
    import httpx

    from app.services import agent_tasks
    from services.n8n_actions.estate_intake import ROUTER_URL

    owner = "d70ff520-04fb-4218-b8b3-7a183641915f"
    monkeypatch.setenv("N8N_INVENTORY_OWNER_ID", owner)
    monkeypatch.setattr(agent_tasks.n8n_action_client, "url", ROUTER_URL)
    monkeypatch.setattr(agent_tasks.n8n_action_client, "key", "unit-test-only")
    monkeypatch.setattr(
        agent_tasks.n8n_action_client,
        "transport",
        httpx.MockTransport(lambda _: pytest.fail("retired writer received a call")),
    )
    args = {
        "area": "TQO",
        "action": "airtable.row",
        "work_key": "tqo/EP03/airtable.row/v1",
        "summary": "File a row for EP03",
        "payload": {"airtable": {"table": "Captures", "fields": {"a": "b"}}},
    }
    step = PlanStep("step-1", "File", ToolCall("n8n.dispatch", args))
    task = AgentTask("held", "File", {"owner_id": owner}, AgentPlan("File", [step]))
    result = await DurableAgentTaskService._runtime_for(task).run_until_blocked("held")
    assert result.task.state is TaskState.WAITING_OWNER
    assert "Airtable is retired" in result.task.owner_handoff["next_action"]
    assert result.approval_token is None and result.task.observations == []


async def test_preexisting_approved_render_stays_unspent_without_touching_provider(monkeypatch):
    from types import SimpleNamespace

    from services.devon.approval import ApprovalQueue, ApprovalState

    queue = ApprovalQueue()
    monkeypatch.setattr(http, "_queue", queue)
    monkeypatch.setattr(http, "_client", lambda: pytest.fail("legacy approval reached provider"))
    operator = SimpleNamespace(id="test-owner")
    body = http.EditDraftBody(**{**draft(), "property": "tqo", "command_id": "cmd-legacy"})
    record, token = queue.request(
        title="Execute EditForge command cmd-legacy",
        what_happens=http.approval_consequence(body.to_intent()),
        requested_by="DEVON:test-owner",
        owner_id=operator.id,
    )
    queue.decide(record.request_id, token, "approve")
    with pytest.raises(HTTPException) as e:
        await http.execute_edit(
            http.ExecuteBody(approval_id=record.request_id, draft=body), operator
        )
    assert e.value.status_code == 409 and e.value.detail["workflow_url"].endswith(
        "qEkGOUsNyVaRAmm6"
    )
    assert queue.get(record.request_id).state is ApprovalState.APPROVED


@pytest.mark.parametrize(
    ("tool", "args"),
    [
        ("n8n.dispatch", {"action": "drive.draft", "summary": "Draft the episode brief"}),
        (
            "n8n.dispatch",
            {"action": "drive.draft", "summary": "Draft the episode brief", "area": "Systems"},
        ),
        (
            "n8n.dispatch",
            {
                "action": "drive.draft",
                "summary": "Draft the episode brief",
                "area": "TSWS",
                "work_key": "tsws/EP04/drive.draft/v1",
            },
        ),
        ("editforge.render", {"intent": {"property": "ascension-caudex"}}),
    ],
)
async def test_explicit_estate_context_cannot_drop_its_owner_on_an_agent_write(tool, args):
    step = PlanStep("s1", "Run", ToolCall(tool, args))
    task = AgentTask(
        "scoped", "Run", {"estate_work_key": "tsws/EP03/drive.draft/v1"}, AgentPlan("Run", [step])
    )
    reply = await DurableAgentTaskService._runtime_for(task).run_until_blocked("scoped")
    assert reply.task.state is TaskState.WAITING_OWNER
    assert reply.approval_token is None and not reply.task.observations
