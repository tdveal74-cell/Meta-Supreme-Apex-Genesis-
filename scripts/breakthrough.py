"""Read an advisory DBI1 review from stdin. Evidence references require human verification."""

import json
import sys

LIMITS = {
    "demand": 20, "awareness": 10, "difference": 10, "packaging": 15,
    "opening": 10, "credibility": 10, "identity": 10, "objection": 5,
    "payoff": 5, "platform": 5,
}


def review(criteria):
    if not isinstance(criteria, dict) or criteria.keys() - LIMITS.keys():
        raise ValueError("Expected a mapping using DBI1 criteria")
    gaps = []
    total = 0
    for name, maximum in LIMITS.items():
        item = criteria.get(name, {})
        if not isinstance(item, dict):
            raise ValueError(name)
        points = item.get("points")
        source = item.get("evidence")
        if points is not None and (type(points) is not int or not 0 <= points <= maximum):
            raise ValueError(name)
        if (points is None or item.get("verified") is not True
                or not isinstance(source, str) or not source.strip()):
            gaps.append(name)
        else:
            total += points
    if gaps:
        return {"advisory": "unverified", "missing": gaps}
    bands = [(95, "priority"), (90, "eligible"), (80, "revise"), (0, "hold")]
    return {"advisory": next(label for floor, label in bands if total >= floor), "total": total}


if __name__ == "__main__":
    print(json.dumps(review(json.load(sys.stdin))))
