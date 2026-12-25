"""Resolve studio render ownership without submitting work or disclosing private inputs."""

from __future__ import annotations

import re
from collections.abc import Mapping

from services.devon.vault import N8N_HOST, WORKFLOWS

_V5 = WORKFLOWS["TQO FINAL V5"]["id"]
_MASTER = WORKFLOWS["TSWS 01 Post-Production Master"]["id"]
_MICRO = "TswsMicroRender26"
_REPAIRS = {
    "sam3": "0H06zFWhKF84NC39",
    "matanyone2": "Vb2PlzRphQ8zs2g0",
    "void": "eizkWcw9TrJ32d1e",
    "wan_vace_uni3c": "7u76xAdrJdNB6Dum",
    "ltx23": "Kdrb7ReSUF2eFPc4",
}
_MANIFEST_KEY = re.compile(r"tsws/(master|micro)/[A-Za-z0-9._:-]{1,120}/[0-9a-f]{64}")
_SHOT_KEY = re.compile(r"tsws/sh070/([a-z0-9_]+)/[A-Za-z0-9_-]+/[0-9a-f]{64}/[0-9]+-[1-9][0-9]*")
_SAFE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,119}")
_ROW_KEYS = {
    "tqo": re.compile(r"tqo/row/[1-9][0-9]*/render/[0-9a-f]{64}"),
    "nco-forge": re.compile(r"nco/row/[1-9][0-9]*/render/[0-9a-f]{64}"),
}


def render_handoff(intent: Mapping, *, work_key=None) -> dict | None:
    """An EditForge command describes a private cut. It is not an n8n row or manifest."""
    brand = intent.get("property")
    if not isinstance(brand, str) or brand not in {"tqo", "nco-forge", "tsws"}:
        return None
    if brand == "tsws":
        workflow = _MICRO if intent.get("deliverable") == "micro-drama" else _MASTER
        required = "Find the existing episode or shot and the exact manifest revision in the TSWS production record."
        key = work_key if isinstance(work_key, str) else ""
        manifest = _MANIFEST_KEY.fullmatch(key)
        shot = _SHOT_KEY.fullmatch(key)
        if shot and shot[1] in _REPAIRS:
            workflow = _REPAIRS[shot[1]]
            required = "Match the original source digest, frame range and repair mode on SH070."
            verified_format = True
        else:
            verified_format = bool(
                manifest and manifest[1] == ("micro" if workflow == _MICRO else "master")
            )
    else:
        workflow = _V5
        required = "Match the production row ID and SHA-256 of its exact approved UTF-8 script."
        verified_format = isinstance(work_key, str) and bool(_ROW_KEYS[brand].fullmatch(work_key))
    info = {
        "status": "awaiting_workflow_owner",
        "workflow_url": f"{N8N_HOST}/workflow/{workflow}",
        "property": brand,
        "next_action": required
        + " Inspect the current owner and destination there before taking up this work.",
        "final_approval": "Tee reviews the exact result in the owning workflow.",
    }
    if verified_format:
        # Syntax only. A caller's key is a lookup aid, never a claim or receipt.
        info["lookup_key"] = work_key
    for field in ("projectId", "cutId", "commandId"):
        value = intent.get(field)
        if isinstance(value, str) and _SAFE_ID.fullmatch(value):
            info[field] = value
    return info


async def retry_handoff(command_id, read_execution):
    """Classify a retry from the stored command. Missing evidence cannot authorize a retry."""
    reason = {
        "status": "owner_unverified",
        "next_action": "Inspect the original EditForge execution and its production owner before retrying.",
    }
    if not isinstance(command_id, str) or not _SAFE_ID.fullmatch(command_id):
        return reason
    try:
        result = await read_execution(command_id, False)
    except Exception:
        return reason
    if not isinstance(result, Mapping):
        return reason
    execution = result.get("execution", result)
    if not isinstance(execution, Mapping):
        return reason
    command = execution.get("command")
    if not isinstance(command, Mapping) or command.get("commandId") != command_id:
        return reason
    if command.get("property") not in ("tqo", "nco-forge", "tsws", "ascension-caudex"):
        return reason
    return render_handoff(command)
