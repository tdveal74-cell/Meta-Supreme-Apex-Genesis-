"""Resolve published n8n workflows against the existing DEVON review catalog."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RULES = json.loads(Path(__file__).with_name("routes.json").read_text())


def bind(records, request):
    registered = {
        r["id"]: r
        for r in json.loads((ROOT / "registry/automations.json").read_text())[
            "workflows"
        ]
    }
    active = {x["id"]: x for x in records if x["active"] and not x["isArchived"]}
    if set(active) != set(registered) or set(active) != set(RULES):
        raise ValueError("registry drift")
    jobs = []
    for wid in sorted(active):
        row = active[wid]
        if row["name"] != registered[wid]["name"] or not row["activeVersionId"]:
            raise ValueError("identity drift")
        units, slug = RULES[wid]
        if "TSWS" in registered[wid]["lane"] and units != ["tsws"]:
            raise ValueError("Director hold required")
        if len(set(units)) != len(units) or not units:
            raise ValueError("bad unit list")
        for unit in units:
            prefix = {"nco-forge": "NCO", "tqo": "TQO"}.get(unit, "WF")
            digest = hashlib.sha256(
                (wid + "/" + row["activeVersionId"]).encode()
            ).hexdigest()
            jobs.append(
                dict(unit=unit, slug=slug, item=prefix + "_" + wid, version=digest)
            )
    packet = request(jobs)
    if packet["release"] is not False:
        raise ValueError("release denied")
    out = {}
    for job, p in zip(jobs, packet["plans"], strict=True):
        wid = job["item"].split("_", 1)[1]
        if (
            p["execute"] is not False
            or p["unit"] != job["unit"]
            or p["item"] != job["item"]
            or p["version"] != job["version"]
            or not p["source"].endswith("/" + job["slug"])
            or p["status"] != ("director_hold" if p["unit"] == "tsws" else "draft")
        ):
            raise ValueError("unexpected routing")
        group = out.setdefault(
            wid,
            dict(
                workflow=wid,
                published=active[wid]["activeVersionId"],
                task=job["slug"],
                disposition=p["status"],
                reviews=[],
            ),
        )
        group["reviews"].append(
            {k: p[k] for k in ("key", "unit", "guard", "review", "execute")}
        )
    return [
        dict(
            **{k: v for k, v in r.items() if k != "reviews"},
            reviews=json.dumps(r["reviews"], sort_keys=True, ensure_ascii=False),
        )
        for r in out.values()
    ]


def event_patch(binding, event):
    """Only matching production versions update a binding. Do not replay work."""
    if (
        binding["workflow"] != event["workflow"]
        or binding["published"] != event["published"]
    ):
        return None
    if (
        event["status"] not in ("success", "error", "crashed", "canceled")
        or event["mode"] == "manual"
    ):
        return None
    if int(event["id"]) <= int(binding["last_run"]):
        return None
    return dict(last_run=str(event["id"]), result=event["status"])
