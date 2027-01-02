"""Offline tests for Hermes learning-loop helpers."""

from services.agent_runtime.contracts import (
    AgentPlan,
    AgentTask,
    Observation,
    PlanStep,
    TaskState,
    ToolCall,
)
from services.agent_runtime.learning_loop import draft_skill_proposal_from_task


def _completed_task() -> AgentTask:
    task = AgentTask(
        task_id="TASK-OK",
        goal="File a receipt",
        context={},
        plan=AgentPlan(
            goal="File a receipt",
            steps=[
                PlanStep(
                    step_id="STEP-01",
                    title="Ask",
                    tool_call=ToolCall(name="operator.read", arguments={}),
                )
            ],
        ),
        state=TaskState.COMPLETED,
    )
    task.observations.append(
        Observation(step_id="STEP-01", ok=True, output="Asked for area")
    )
    return task


def test_draft_skill_proposal_from_completed_task() -> None:
    proposal = draft_skill_proposal_from_task(_completed_task())
    assert proposal is not None
    assert proposal.source_task_id == "TASK-OK"
    assert proposal.state.value == "proposed"
    assert "Asked for area" in proposal.instructions


def test_draft_skill_proposal_skips_incomplete_task() -> None:
    task = _completed_task()
    task.state = TaskState.RUNNING
    assert draft_skill_proposal_from_task(task) is None


def test_receipt_policy_candidate_survives_draft_and_evaluation():
    import json

    from app.services.skill_evaluation_policy import run_receipt_policy, validate_runner_evidence
    task = _completed_task()
    policy = dict(format="receipt-policy-v1", default="UNVERIFIED",
                  rules=dict(verified="VERIFIED", failed="FAILED", missing="UNVERIFIED"))
    task.observations[0] = Observation(step_id="STEP-01", ok=True, output=json.dumps(policy))
    proposal = draft_skill_proposal_from_task(task)
    assert proposal.state.value == "proposed"
    assert json.loads(proposal.instructions) == policy
    evidence = run_receipt_policy(proposal.description, proposal.instructions)
    validate_runner_evidence(evidence, source_task_id=task.task_id)
    policy["rules"]["failed"] = "VERIFIED"
    task.observations[0] = Observation(step_id="STEP-01", ok=True, output=json.dumps(policy))
    bad = draft_skill_proposal_from_task(task)
    assert not all(x["passed"] for x in run_receipt_policy(bad.description, bad.instructions)["checks"])


def test_ambiguous_receipts_stay_prose():
    task = _completed_task()
    table = '{"format":"receipt-policy-v1","default":"UNVERIFIED","rules":{"verified":"VERIFIED","failed":"FAILED","missing":"UNVERIFIED"}}'
    for output in [table + " " * 501, table.replace("{", '{"extra":true,', 1),
                   table.replace("{", '{"format":"other",', 1), table + " trailing"]:
        task.observations[0] = Observation(step_id="STEP-01", ok=True, output=output)
        assert draft_skill_proposal_from_task(task).instructions.startswith("Goal pattern:")
    task.observations[0] = Observation(step_id="STEP-01", ok=True, output=table)
    task.observations.append(Observation(step_id="STEP-02", ok=True, output=table))
    assert draft_skill_proposal_from_task(task).instructions.startswith("Goal pattern:")
