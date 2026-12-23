#!/usr/bin/env python3
"""DEVON TQO/NCO five-tool motion selector: local, read-only and fail-closed.

Returns a structured draft plan. Does not install, render, publish, upload,
spend credits, create n8n edits, or change the existing production queue.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "source_registry.json"
BRANDS = ("tqo", "nco-forge")
ROLES = {
    "video-shotcraft": "shot_recipe",
    "video-motion-craft": "existing_media_edit",
    "motion-lab": "thumbnail_capability_on_license_hold",
    "every-frame-is-code": "deterministic_explainer",
    "cinecode": "original_story_sequence",
}


class Hold(ValueError):
    pass


def registry():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if tuple(sorted(data["sources"])) != tuple(sorted(ROLES)):
        raise Hold("Five source entries are required")
    for key, record in data["sources"].items():
        if not re.fullmatch(r"[0-9a-f]{40}", record["sha"]):
            raise Hold("Unpinned source: " + key)
        if key != "motion-lab" and record["license"] not in ("Apache-2.0", "MIT"):
            raise Hold("Missing license: " + key)
    return data


def plan(brand, tool, content_id, media=None):
    data = registry()
    if brand not in BRANDS:
        raise Hold("Unknown show; no fallback")
    if tool not in ROLES:
        raise Hold("Unknown tool; no fallback")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", content_id):
        raise Hold("Invalid traceable content ID")
    record = data["sources"][tool]
    if record["license_status"] != "allowed":
        raise Hold("Tool license unresolved; no code import or execute")
    if tool == "video-motion-craft" and not media:
        raise Hold("Finishing requires an existing approved local video path")
    if media and (
        not isinstance(media, str)
        or media.startswith(("http:", "https:"))
        or ".." in Path(media).parts
    ):
        raise Hold("Only non-traversing local media paths may be proposed")
    return {
        "content_id": content_id,
        "brand": brand,
        "role": ROLES[tool],
        "tool": tool,
        "source_url": record["repository"],
        "source_sha": record["sha"],
        "media_candidate": media,
        "status": "DRAFT_ONLY",
        "rendered": False,
        "deployed": False,
        "requires": [
            "existing approved script",
            "current presenter/voice/wardrobe evidence",
            "independent QC",
            "owner release approval",
        ],
        "brand_constraints": data["brands"][brand]["rules"],
        "restrictions": [
            "no new AI credits",
            "no network writes",
            "no production replacements",
            "no automated publishing",
        ],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--brand", choices=BRANDS, required=True)
    ap.add_argument("--tool", choices=list(ROLES), required=True)
    ap.add_argument("--content-id", required=True)
    ap.add_argument("--media")
    x = ap.parse_args()
    try:
        print(json.dumps(plan(x.brand, x.tool, x.content_id, x.media), indent=2))
    except Hold as error:
        ap.error(str(error))


if __name__ == "__main__":
    main()
