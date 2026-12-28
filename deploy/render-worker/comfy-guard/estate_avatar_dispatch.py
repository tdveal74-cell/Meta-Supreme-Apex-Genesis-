"""Capability checks for the existing authenticated presenter bridge."""
import hashlib
import json
import os
import re
import tempfile
from http.client import HTTPException as HttpClientError
from http.client import HTTPSConnection
from pathlib import Path

from estate_comfy_dispatch import canonical
from fastapi import HTTPException, Request

BROKER_HOST = "n8n.editforge.online"
BROKER_PATH = "/webhook/estate-worker-redeem-v1"


async def estate_input(request: Request):
    return (request.headers.get("X-Estate-Ticket"), request.headers.get("X-Estate-Work-Key"), await request.json())


def _consume(wire):
    connection = HTTPSConnection(BROKER_HOST, timeout=8)
    try:
        connection.request("POST", BROKER_PATH, json.dumps(wire), {"content-type": "application/json"})
        response = connection.getresponse()
        if response.status != 200:
            raise HTTPException(409 if response.status in (403, 409) else 503,
                                "Dispatch held. Inspect the owner before retry.")
        data = response.read(4097)
        if len(data) > 4096:
            raise ValueError("oversized broker receipt")
        return json.loads(data)
    finally:
        connection.close()


def authorize(submission, route, binding=None, consume=_consume):
    ticket, key, body = submission
    if not isinstance(key, str) or not 1 <= len(key) <= 128 or not re.fullmatch("[0-9a-f]{64}", ticket or ""):
        raise HTTPException(409, "The owning estate workflow must issue a dispatch grant.")
    try:
        content = body if binding is None else {**binding, "body": body}
        digest = hashlib.sha256(canonical(content).encode()).hexdigest()
        wire = {"work_key": key, "ticket": ticket, "route": route, "body_sha256": digest}
        receipt = consume(wire)
        if not isinstance(receipt, dict) or receipt.get("consumed") is not True or any(
                receipt.get(k) != wire[k] for k in ("work_key", "route", "body_sha256")):
            raise HTTPException(503, "Dispatch receipt mismatch.")
        if route == "avatar.submit" and not re.fullmatch("[0-9a-f]{64}", receipt.get("continuation") or ""):
            raise HTTPException(503, "The provider handoff was not confirmed.")
        return receipt
    except (OSError, HttpClientError, UnicodeError, ValueError) as exc:
        raise HTTPException(503, "Dispatch could not be confirmed. Inspect the owning run.") from exc


def approved_bytes(record, file, save=None):
    try:
        expected = json.loads(record["result"])
        if expected.get("bridge_verified") is not True or not re.fullmatch("[0-9a-f]{64}", expected.get("output_sha256") or ""):
            raise ValueError("missing verified result")
        with file.open("rb") as source:
            actual = hashlib.sha256()
            total = 0
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                actual.update(chunk)
                if save is not None:
                    save.write(chunk)
                total += len(chunk)
        if not total or expected.get("size_bytes") != total or expected["output_sha256"] != actual.hexdigest():
            raise ValueError("output changed")
        return actual.hexdigest()
    except (KeyError, TypeError, OSError, ValueError) as exc:
        raise HTTPException(409, "Approval held: current clip differs from its verified result.") from exc

def pin_clip(record, folder, decide):
    """Keep exactly the bytes inspected at issuance, even if the working file changes."""
    store = folder / ".estate-approved"
    store.mkdir(mode=0o700, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=store, delete=False) as snapshot:
            temporary = Path(snapshot.name)
            version = approved_bytes(record, folder/"result.mp4", snapshot)
            snapshot.flush()
            os.fsync(snapshot.fileno())
            os.fchmod(snapshot.fileno(),0o400)
        decide(version)
        pinned = store/(version+".mp4")
        try:
            os.link(temporary,pinned)
        except FileExistsError:
            approved_bytes(record,pinned)
        return version
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def authorize_clip(submission, job_id, record, folder):
    return pin_clip(record,folder,lambda version: authorize(
        submission,"avatar.approve",{"job_id":job_id,"output_sha256":version}))


def delivery_file(record, folder):
    approval = json.loads(record["approval"]) if record.get("approval") else {}
    version = approval.get("estate_result_sha256")
    if version is None:
        # First delivery of a previously accepted clip. Preserve that historical
        # decision and cache only bytes matching its original renderer receipt.
        try:
            original_version = json.loads(record["result"]).get("output_sha256", "")
        except (ValueError, TypeError, KeyError):
            original_version = ""
        if re.fullmatch("[a-f0-9]{64}",original_version or "") and (folder/".estate-approved"/(original_version+".mp4")).is_file():
            version = original_version
        else:
            version = pin_clip(record,folder,lambda _: None)
    if not isinstance(version,str) or not re.fullmatch("[a-f0-9]{64}",version):
        raise HTTPException(409,"Approved clip version is unavailable.")
    path = folder/".estate-approved"/(version+".mp4")
    if approved_bytes(record,path) != version:
        raise HTTPException(409,"Approved clip version mismatch.")
    return path
