"""Consume one estate grant immediately before Comfy enqueues a TSWS graph."""
import asyncio
import hashlib
import json
import math
import os
import re

BROKER = "https://n8n.editforge.online/webhook/estate-worker-redeem-v1"
ROUTE = "comfy.prompt"
ASSET = re.compile(r"(?:^|[/\\])(?:TSWS(?:[_. /-]|$)|SH[0-9]{3}(?:[_. /-]|$))", re.I)


class Hold(Exception):
    def __init__(self, text, status=409):
        super().__init__(text)
        self.status = status


def js_number(value):
    """The JSON.stringify decimal form for finite IEEE-754 prompt values."""
    if isinstance(value, int):
        if abs(value) > 2**53 - 1:
            raise Hold("Use a string for integer prompt values outside the interoperable range.")
        return str(value)
    if not math.isfinite(value):
        raise Hold("Prompt has non-finite numeric input.")
    if not value:
        return "0"
    if value < 0:
        return "-" + js_number(-value)
    parts = repr(value).lower().split("e")
    significand = parts[0]
    exponent = int(parts[1]) if len(parts) > 1 else 0
    left, _, right = significand.partition(".")
    digits = (left + right).rstrip("0")
    point = len(left) + exponent
    if 1e-6 <= value < 1e21:
        if point <= 0:
            return "0." + "0" * -point + digits
        if point >= len(digits):
            return digits + "0" * (point - len(digits))
        return digits[:point] + "." + digits[point:]
    power = point - 1
    mantissa = digits[0] + ("." + digits[1:] if len(digits) > 1 else "")
    return mantissa + "e" + ("+" if power >= 0 else "") + str(power)


def canonical(value):
    if isinstance(value, dict):
        keys = sorted(value, key=lambda key: key.encode("utf-16-be"))
        return "{" + ",".join(canonical(k) + ":" + canonical(value[k]) for k in keys) + "}"
    if isinstance(value, list):
        return "[" + ",".join(canonical(v) for v in value) + "]"
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return js_number(value)
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


def has_asset(value):
    if isinstance(value, str):
        return bool(ASSET.search(value))
    if isinstance(value, list):
        return any(has_asset(item) for item in value)
    if isinstance(value, dict):
        return any(has_asset(item) for item in value.values())
    return False


def scoped(prompt):
    if not isinstance(prompt, dict):
        return False
    if os.getenv("ESTATE_REQUIRE_ALL_PROMPT_GRANTS") == "1":
        return True
    return any(isinstance(node, dict) and (
        str(node.get("class_type", "")).lower().startswith("tsws")
        or has_asset(node.get("inputs", {}))) for node in prompt.values())


async def _consume(wire):
    # This transport belongs to the Comfy host. The bridge also imports canonical().
    import aiohttp

    try:
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=8), trust_env=False) as session:
            async with session.post(BROKER, json=wire, allow_redirects=False) as response:
                if response.status != 200:
                    raise Hold("Dispatch held. Reconcile with the owner before retry.",
                               409 if response.status in (403, 409) else 503)
                return await response.json()
    except aiohttp.ClientError as exc:
        raise Hold("Dispatch could not be confirmed. Inspect the owning run before retry.", 503) from exc


async def redeem(data, cap, was_scoped, consume=_consume):
    # Detect protected inputs both before and after trusted server prompt rewrites.
    if cap is None and not was_scoped and not scoped(data.get("prompt")):
        return
    if not isinstance(cap, dict) or not isinstance(cap.get("ticket"), str) or not re.fullmatch("[0-9a-f]{64}", cap["ticket"]):
        raise Hold("An estate dispatch grant is required; resume through the owner.")
    key = cap.get("work_key")
    if not isinstance(key, str) or not 1 <= len(key) <= 128:
        raise Hold("Work key is missing or invalid.")
    if set(data) - {"prompt", "client_id"}:
        raise Hold("Scoped prompt carries parameters outside the dispatch contract.")
    try:
        digest = hashlib.sha256(canonical({"prompt": data["prompt"]}).encode()).hexdigest()
        wire = {"ticket": cap["ticket"], "work_key": key, "route": ROUTE, "body_sha256": digest}
        ack = await consume(wire)
        if not isinstance(ack, dict) or ack.get("consumed") is not True or any(
                ack.get(k) != wire[k] for k in ("work_key", "route", "body_sha256")):
            raise Hold("Dispatch receipt mismatch.", 503)
    except (asyncio.TimeoutError, UnicodeError, ValueError) as exc:
        raise Hold("Dispatch could not be confirmed. Inspect the owning run before retry.", 503) from exc
