"""TQO Research, read from its record rather than described.

``n8n/tqo-research/workflow.json`` is the active version of TQO Research
(``0zLNB34UOOTq6mck``) from the active readback. The disabled writer retains its two-column contract.
The behaviour of the bodies is tested by
``n8n/tqo-research/research.test.mjs`` in the standalone job.
"""

from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).parent / "n8n" / "tqo-research"
RECORD = json.loads((HERE / "workflow.json").read_text())
NODES = {node["name"]: node for node in RECORD["nodes"]}

MIRRORS = {
    "Local evidence checks": "local_evidence_checks.js",
    "Local Script Doctor": "local_script_doctor.js",
    "Publisher selection": "publisher_selection.js",
    "Evidence only - approval required": "evidence_only_approval_required.js",
    "Free source batches": "free_source_batches.js",
    "Normalize extract reply": "normalize_extract_reply.js",
    "Normalize extract retry": "normalize_extract_retry.js",
    "Normalize doctor reply": "normalize_doctor_reply.js",
    "Normalize doctor retry": "normalize_doctor_retry.js",
    "Credit Floor": "credit_floor.js",
    "Rows Needing Sources": "rows_needing_sources.js",
    "Build Extract Prompt": "build_extract_prompt.js",
    "Quote Check": "quote_check.js",
    "Build Doctor Prompt": "build_doctor_prompt.js",
    "Compose Approved Sources": "compose_approved_sources.js",
}


def test_the_record_names_the_workflow_and_a_published_version() -> None:
    assert RECORD["workflowId"] == "0zLNB34UOOTq6mck"
    assert RECORD["active"] is True
    assert RECORD["versionId"]


def test_every_code_node_matches_its_mirror_and_every_mirror_has_a_node() -> None:
    code_nodes = {name for name, node in NODES.items() if node["type"] == "n8n-nodes-base.code"}
    assert code_nodes == set(MIRRORS)
    for name, mirror in MIRRORS.items():
        assert NODES[name]["parameters"]["jsCode"] == (HERE / mirror).read_text(), f"{name} drifted from {mirror}"
    on_disk = {path.name for path in HERE.glob("*.js")}
    assert on_disk == set(MIRRORS.values())


def test_the_stage_writes_sources_and_a_note_and_never_the_status() -> None:
    writes = [node for node in NODES.values() if node["type"] == "n8n-nodes-base.dataTable" and node["parameters"].get("operation") == "update"]
    assert len(writes) == 1
    columns = writes[0]["parameters"]["columns"]["value"]
    assert set(columns) == {"sources", "research_note"}
    # Both shows since the NCO ruling: the row's own table travels with it.
    assert writes[0]["parameters"]["dataTableId"]["value"] == "={{ $json.tableRef }}"
    reads = {node["name"]: node["parameters"]["dataTableId"]["value"] for node in NODES.values() if node["type"] == "n8n-nodes-base.dataTable" and node["parameters"].get("operation") == "get"}
    assert reads == {"Get TQO Idea Rows": "2GtmrFcTNqVMbddh", "Get NCO Idea Rows": "DSH1tn4TZjzAEKxp"}


def test_it_runs_daily_at_0940_utc_and_alarms_through_the_shared_handler() -> None:
    schedules = [node for node in NODES.values() if node["type"] == "n8n-nodes-base.scheduleTrigger"]
    assert len(schedules) == 1
    assert schedules[0]["parameters"]["rule"]["interval"] == [{"field": "cronExpression", "expression": "40 9 * * *"}]
    assert RECORD["settings"]["timezone"] == "Etc/UTC"
    assert RECORD["settings"]["errorWorkflow"] == "GbeNilHQzjmoWDz3"


def test_free_route_bypasses_paid_nodes_and_preserves_the_dormant_floor() -> None:
    edges = {src: [e["node"] for branch in v.get("main", []) for e in (branch or [])] for src, v in RECORD["connections"].items()}
    assert edges["Firecrawl Balance"] == ["Credit Floor"]
    assert edges["Credit Floor"] == ["Get TQO Idea Rows"]
    assert edges["Get TQO Idea Rows"] == ["Get NCO Idea Rows"]
    assert edges["Get NCO Idea Rows"] == ["Rows Needing Sources"]
    # Without this an empty table emits no item and n8n stops the chain, so one
    # show with no Idea rows would silently stop research for the other.
    for name in ("Get TQO Idea Rows", "Get NCO Idea Rows"):
        assert NODES[name].get("alwaysOutputData") is True, name
    for trigger in ("Run Research by Hand", "Daily 09:40Z Research"):
        assert edges[trigger] == ["Get TQO Idea Rows"]
        seen = set()
        queue = [trigger]
        while queue:
            name = queue.pop()
            if name not in seen:
                seen.add(name)
                queue.extend(edges.get(name, []))
        assert "Local Script Doctor" in seen
        assert "Write Research to Row" not in seen
        assert not any("Firecrawl" in key or "Claude" in key for key in seen)
    assert NODES["Write Research to Row"]["disabled"] is True
