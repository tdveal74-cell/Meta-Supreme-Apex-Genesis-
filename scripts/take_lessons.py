"""Private review only. Read a JSON array on stdin and print advisory groups.
Each row uses stable scope (brand + applicable setup), cue (D01..D10 or OTHER),
defect (controlled symptom key), content, take (original take ID across exports),
revision, range, evidence (private locator), condition, fix and retest strings.
Optional failed_approved_fix is the prior approved rule ID if it failed again.
Use a blank string for missing data. No evidence is fetched or executed.
"""
import json
import sys

CUES = {f"D{i:02}" for i in range(1, 11)} | {"OTHER"}
KEY = ("scope", "cue", "defect")
SOURCE = ("content", "take", "revision", "range", "evidence")
RULE = ("condition", "fix", "retest")


def summarize(rows):
    if not isinstance(rows, list):
        raise ValueError("Expected a complete list of observations")
    groups = {}
    held = set()
    counterevidence = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected a finding object")
        def value(field, row=row):
            raw = row.get(field, "")
            if not isinstance(raw, str):
                raise ValueError("Use text fields only")
            return raw.strip()
        key = tuple(" ".join(value(k).split()).casefold() for k in KEY)
        source = tuple(value(k) for k in SOURCE)
        rule = tuple(value(k) for k in RULE)
        prior = value("failed_approved_fix")
        if prior:
            counterevidence.setdefault(key, set()).add((prior, source))
        if not all(key + source + rule) or key[1].upper() not in CUES:
            held.add((key, source, rule))
            continue
        group = groups.setdefault(key, {})
        group.setdefault(rule, set()).add(source)
    result = []
    for key, proposals in sorted(groups.items()):
        takes = {ref[:2] for refs in proposals.values() for ref in refs}
        state = "OBSERVED" if len(takes) == 1 else "REVIEW_ONLY"
        if key in counterevidence or len(proposals) > 1 or any(k == key for k, _, _ in held):
            state = "HOLD"
        result.append(dict(scope=key[0], cue=key[1].upper(), defect=key[2],
                           distinct_takes=len(takes), status=state,
                           proposals=[dict(zip(RULE, r, strict=True), sources=sorted(refs))
                                      for r, refs in sorted(proposals.items())]))
    return dict(groups=result, unverified=sorted(held),
                counterevidence=[(k, sorted(v)) for k, v in sorted(counterevidence.items())],
                release=False, promote=False)


if __name__ == "__main__":
    print(json.dumps(summarize(json.load(sys.stdin)), ensure_ascii=False))
