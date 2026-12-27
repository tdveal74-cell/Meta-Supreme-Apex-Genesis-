"""Deterministic intake for review only. No external actions."""

import hashlib
import json
import re
from pathlib import Path

import bridge

ROOT = Path(__file__).resolve().parents[1]
WORK = json.loads((ROOT / "workflows.json").read_text())
LOOK = json.loads((ROOT / "styles.json").read_text())
UNITS = {
    "devon": "Council review and owner decision",
    "tqo": "Keep approved voice, gestures and signature cards.",
    "nco-forge": "Fictional records only. Keep three chevrons above the anvil.",
    "tsws": "TSWS Director only. Preserve locked photorealism and canon.",
    "roo-riff": "Check age suitability and consistency with approved characters.",
    "clipops": "Verify campaign terms, source rights and clip bounds.",
    "acx": "Check approved project references before treatment.",
    "editforge": "Respect existing render queue and source rights.",
    "revenue": "No contact, commitments or payments.",
    "career": "Private review only. No submissions.",
    "publishing": "Preserve author voice. Confirm edits before publication.",
    "infrastructure": "Read only. No deployment or credential changes.",
}


def route(unit, slug, item, version, look=None, media=None, known=()):
    if unit not in UNITS or slug not in WORK:
        raise ValueError("unknown target")
    if not all(
        isinstance(x, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", x)
        for x in [item, version]
    ):
        raise ValueError("missing identity or version")
    row = WORK[slug]
    if look is not None and (type(look) is not int or not 1 <= look <= 8):
        raise ValueError("unknown look")
    if media is not None and (
        unit not in bridge.BRANDS
        or not look
        or not str(media).endswith(".mp4")
        or ":" in str(media)
        or not Path(media).is_file()
    ):
        raise ValueError("local presenter clip and look required")
    if row["mode"] == "reference" and (look or media):
        raise ValueError("catalog reference only")
    digest = None
    if media is not None:
        path = Path(media)
        prefix = {"tqo": "TQO_", "nco-forge": "NCO_"}[unit]
        if path.is_symlink() or ".." in path.parts or not path.resolve().name.startswith(prefix):
            raise ValueError("media brand mismatch or ambiguous path")
        if not item.startswith(prefix) or not (
            path.stem == item or path.stem.startswith(item + "_")
        ):
            raise ValueError("content ID mismatch")
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != version:
            raise ValueError("input version mismatch")
    key = hashlib.sha256(json.dumps([unit, slug, item, version, look, digest]).encode()).hexdigest()
    if key in known:
        return {"key": key, "status": "reuse"}
    result = dict(
        key=key,
        status="reference"
        if row["mode"] == "reference"
        else "director_hold"
        if unit == "tsws"
        else "draft",
        unit=unit,
        item=item,
        version=version,
        workflow=row,
        guard=UNITS[unit],
        source="https://learn.chatgpt.com/use-cases/" + slug,
        execute=False,
    )
    if look:
        result["concept"] = LOOK[look - 1]
    if media:
        result["motion"] = bridge.plan(unit, "video-motion-craft", item, str(media))
    return result


def batch(inputs, known=()):
    seen = set(known)
    for record in inputs:
        plan = route(**record, known=seen)
        seen.add(plan["key"])
        yield plan


if __name__ == "__main__":
    import sys

    print(json.dumps(list(batch(json.load(sys.stdin))), indent=2))
