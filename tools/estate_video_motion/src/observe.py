"""Host adapter for the existing field client. Trigger on n8n event log changes."""

import json
import subprocess
import sys
from pathlib import Path

import bindings

SQL = """
SELECT json_build_object('workflow',w.id,'published',w."activeVersionId",
   'id',e.id,'status',e.status,'mode',e.mode)
FROM workflow_entity w JOIN LATERAL (
 SELECT id,status,mode FROM execution_entity
 WHERE "workflowId"=w.id AND "workflowVersionId"=w."activeVersionId"
 AND mode <> 'manual' AND status in ('success','error','crashed','canceled')
 AND "deletedAt" IS NULL ORDER BY id DESC LIMIT 1
) e ON TRUE WHERE w.active AND NOT w."isArchived"
"""


def latest():
    cmd = [
        "docker",
        "exec",
        "-i",
        "n8n-postgres-1",
        "sh",
        "-c",
        'exec psql -X -qAt -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"',
    ]
    result = subprocess.check_output(
        cmd,
        input="BEGIN READ ONLY; SET LOCAL statement_timeout=3000;" + SQL + ";COMMIT;",
        text=True,
        timeout=8,
    )
    return {r["workflow"]: r for r in map(json.loads, result.splitlines())}


def mandate(row, event):
    """Validate the owner and scope before a terminal review can earn a receipt."""
    route = bindings.RULES.get(row["workflow"])
    if not route or row["published"] != event["published"] or row["workflow"] != event["workflow"]:
        raise ValueError("EMV2 unbound version")
    units, task = route
    entries = json.loads(row["reviews"])
    if (
        not units
        or len(set(units)) != len(units)
        or [entry["unit"] for entry in entries] != units
        or any(entry.get("execute") is not False for entry in entries)
        or row["task"] != task
        or row["disposition"] != ("director_hold" if "tsws" in units else "draft")
        or ("tsws" in units and units != ["tsws"])
        or event["mode"] == "manual"
        or event["status"] not in ("success", "error", "crashed", "canceled")
    ):
        raise ValueError("EMV2 ownership, authority or event hold")
    return {
        "policy": "DEVON Executive Mandate V2",
        "priority": ["cleared_revenue", "employment", "enterprise", "flagship_quality", "repeatable_delivery"],
        "register": "V2-EER",
        "portfolio": "private",
        "payment": "unverified",
        "release": False,
        "spend": False,
        "contact": False,
        "result": event["status"],
    }


def evaluate(row, event):
    import hashlib

    import link

    jobs = []
    for item in json.loads(row["reviews"]):
        unit = item["unit"]
        prefix = {"tqo": "TQO", "nco-forge": "NCO"}.get(unit, "WF")
        digest = hashlib.sha256(
            (row["workflow"] + "/" + row["published"] + "/" + str(event["id"])).encode()
        ).hexdigest()
        jobs.append(
            dict(unit=unit, slug=row["task"], item=prefix + "_" + row["workflow"], version=digest)
        )
    if not jobs:
        raise ValueError("empty reviews")
    decision = mandate(row, event)
    response = link.request(jobs)
    if response["release"] is not False:
        raise ValueError("unsafe result")
    for job, expected, plan in zip(
        jobs, json.loads(row["reviews"]), response["plans"], strict=True
    ):
        if (
            plan["status"] != row["disposition"]
            or plan["execute"] is not False
            or plan["review"] != expected["review"]
            or plan["unit"] != job["unit"]
            or plan["version"] != job["version"]
            or plan["guard"] != expected["guard"]
        ):
            raise ValueError("review drift")
    # Preserve readback of immutable pre-V2 receipts without issuing a legacy one.
    if str(event["id"]) == str(row["last_run"]):
        legacy = hashlib.sha256(json.dumps(response, sort_keys=True).encode()).hexdigest()
        if row.get("receipt") == legacy:
            return legacy
        # Read back an existing V2 receipt without issuing it for new events.
        former = {k: v for k, v in decision.items() if k not in ("register", "portfolio")}
        former["priority"] = ["cleared_revenue", "flagship_quality", "repeatable_delivery"]
        prior = hashlib.sha256(
            json.dumps(dict(response, mandate=former), sort_keys=True).encode()
        ).hexdigest()
        if row.get("receipt") == prior:
            return prior
    response = dict(response, mandate=decision)
    return hashlib.sha256(json.dumps(response, sort_keys=True).encode()).hexdigest()


def sync(client, config, events, cache, review=evaluate):
    path = "data-tables/" + config["table"] + "/rows"
    expected = config["pins"]
    if all(cache.get(k) == v["id"] for k, v in events.items()):
        return 0
    rows = client.api(path + "?limit=200")
    data = {x["workflow"]: x for x in rows["data"]}
    if rows.get("nextCursor") or set(data) != set(expected) or len(data) != len(rows["data"]):
        raise ValueError("workflow table changed")
    for key, row in data.items():
        if (
            client.sha(
                {k: row[k] for k in ("workflow", "published", "task", "disposition", "reviews")}
            )
            != expected[key]
        ):
            raise ValueError("binding changed")
    total = 0
    for key, event in events.items():
        row = data.get(key)
        if not row or row["published"] != event["published"]:
            print("HOLD unregistered workflow version", key, file=sys.stderr)
            continue
        patch = bindings.event_patch(row, event)
        if patch:
            patch["receipt"] = review(row, event)
            conditions = [
                dict(columnName=k, condition="eq", value=row[k])
                for k in ("workflow", "published", "last_run")
            ]
            response = client.api(
                path + "/update",
                dict(
                    filter=dict(type="and", filters=conditions),
                    data=patch,
                    returnData=True,
                ),
                "PATCH",
            )
            if len(response) != 1 or any(response[0][k] != v for k, v in patch.items()):
                raise ValueError("update was not verified")
            total += 1
    cache.clear()
    cache.update(
        {
            k: e["id"]
            for k, e in events.items()
            if k in data and data[k]["published"] == e["published"]
        }
    )
    return total


if __name__ == "__main__":
    import fcntl

    home = Path.cwd()
    sys.path.insert(0, str(home))
    import field

    with open(home / "binding/lock", "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        cfg = json.loads((home / "binding/state.json").read_text())
        path = home / "binding/last.json"
        cache = json.loads(path.read_text()) if path.exists() else {}
        before = cache.copy()
        n = sync(field, cfg, latest(), cache)
        if before != cache:
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(cache))
            tmp.replace(path)
        print("Verified updates", n)
