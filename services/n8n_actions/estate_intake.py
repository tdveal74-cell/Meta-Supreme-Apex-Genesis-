"""Hand supported estate jobs to their sole n8n owner without treating filing as completion."""

from __future__ import annotations

import re

import httpx

from services.devon.vault import N8N_HOST, WORKFLOWS, ZAPIER_MCP_TOOLS
from services.n8n_actions.client import ROUTER_URL

INTAKE_WORKFLOW = N8N_HOST + "/workflow/" + WORKFLOWS["Intake Former"]["id"]
INTAKE_URL = N8N_HOST + "/webhook/devon-intake"
_AREAS = {"tqo": "TQO", "nco": "NCO", "nco-forge": "NCO", "tsws": "Podcast", "podcast": "Podcast"}
_INTENT = re.compile("[0-9A-HJKMNP-TV-Z]{26}")
# Keep the explicit action on the same route as the Job Driver's selectAction.
_DRAFT = re.compile(
    r"\b(draft|outline|script|memo|brief|synopsis|treatment|checklist|essay|one[ -]?pager|one page)\b",
    re.I,
)
_OTHER = re.compile(
    r"\b(airtable|notion|sheet|row|calendar|email|mail|send|publish|upload|deploy|delete|render|tweet|post to)\b",
    re.I,
)


def is_estate_dispatch(args):
    if args.get("action") == "spine.echo" and "work_key" not in args:
        return False
    return str(args.get("area", "")).strip().lower() in _AREAS or "work_key" in args


def intake_body(args):
    brand = str(args.get("area", "")).strip().lower()
    key = args.get("work_key")
    if brand not in _AREAS or not isinstance(key, str) or not 8 <= len(key) <= 128:
        raise ValueError("Supply the production area and its stable asset/action/version work_key.")
    if not re.fullmatch(r"[A-Za-z0-9._:-]+(/[A-Za-z0-9._:-]+){2,}", key):
        raise ValueError("Use the existing asset/action/version work_key.")
    parts = key.split("/")
    if parts[0] != {"nco-forge": "nco", "podcast": "tsws"}.get(brand, brand):
        raise ValueError("The work_key belongs to another production area.")
    summary, payload, action = args.get("summary"), args.get("payload", {}), args.get("action")
    if (
        not isinstance(summary, str)
        or summary.strip() != summary
        or not 8 <= len(summary) <= 500
        or not isinstance(payload, dict)
    ):
        raise ValueError(
            "A scoped summary of 8 to 500 characters and an object payload are required."
        )
    if parts[-2] != action:
        raise ValueError("The work_key must identify this exact asset, action and version.")
    if action == "airtable.row":
        raise ValueError("Airtable is retired. Match the row in its owning n8n data table.")
    if action == "zapier.mcp":
        z = payload.get("zapier")
        if set(payload) != {"zapier"} or not isinstance(z, dict) or set(z) != {"tool", "arguments"}:
            raise ValueError("One typed Zapier job is required.")
        if (
            not isinstance(z["tool"], str)
            or z["tool"] not in ZAPIER_MCP_TOOLS
            or not isinstance(z["arguments"], dict)
        ):
            raise ValueError("Supply an allowlisted Zapier tool and its argument object.")
    elif action == "drive.draft":
        if set(payload) - {"note"} or (
            "note" in payload
            and (
                not isinstance(payload["note"], str)
                or not payload["note"]
                or payload["note"] != payload["note"].strip()
                or len(payload["note"].encode("utf-16-le")) > 2000
            )
        ):
            raise ValueError("Supply the note supported by the Drive draft intake.")
        if (
            len(summary.encode("utf-16-le")) > 600
            or not _DRAFT.search(summary)
            or _OTHER.search(summary)
        ):
            raise ValueError(
                "The shared intake cannot route this exact description to the Drive draft writer."
            )
    else:
        raise ValueError(
            "This operation has no equivalent estate intake writer. Inspect its owning workflow."
        )
    return {
        "idempotency_key": key,
        "area": _AREAS[brand],
        "summary": summary,
        "blast_radius": "reversible_write",
        "level": 2,
        "payload": payload,
        "actor": {"type": "devon", "source": "devon-agent-runtime"},
    }


def held(reason, key=None):
    item = {
        "status": "awaiting_workflow_owner",
        "workflow_url": INTAKE_WORKFLOW,
        "next_action": reason,
        "final_approval": "Tee decides on the exact result in the owning workflow.",
    }
    if key:
        item["lookup_key"] = key
    return item


async def submit(client, body):
    # A token configured for a different router must never be sent to this host.
    if client.url != ROUTER_URL or not client.key:
        return held(
            "The approved estate intake connection is unavailable. Inspect the intake before starting.",
            body["idempotency_key"],
        )
    key = body["idempotency_key"]
    try:
        async with httpx.AsyncClient(
            timeout=client.timeout_seconds,
            follow_redirects=False,
            trust_env=False,
            transport=client.transport,
        ) as http:
            reply = await http.post(INTAKE_URL, headers={"x-devon-key": client.key}, json=body)
        data = reply.json()
    except (httpx.HTTPError, ValueError):
        return held(
            "The intake response did not confirm ownership. Reconcile this key before another submission.",
            key,
        )
    if isinstance(data, dict):
        if reply.status_code == 409:
            owner = data.get("owner_intent") if data.get("held") is True else None
        elif reply.status_code == 200 and (
            data.get("filed") is True or data.get("duplicate") is True
        ):
            owner = data.get("intent_id")
        else:
            owner = None
        if isinstance(owner, str) and _INTENT.fullmatch(owner):
            return {
                **held(
                    "Inspect the existing intent and its destination in the Live State Ledger.", key
                ),
                "intent_id": owner,
                "workflow_url": N8N_HOST + "/workflow/" + WORKFLOWS["Live State Ledger"]["id"],
            }
    return held(
        "The intake response did not confirm ownership. Reconcile this key before another submission.",
        key,
    )
