import pytest

from scripts.breakthrough import LIMITS, review


def fixture(total):
    result = {}
    for key, limit in LIMITS.items():
        points = min(total, limit)
        result[key] = dict(points=points, evidence="fixture", verified=True)
        total -= points
    return result


def test_bands():
    assert sum(LIMITS.values()) == 100
    for n, label in [(0, "hold"), (79, "hold"), (80, "revise"), (89, "revise"),
                     (90, "eligible"), (94, "eligible"), (95, "priority"), (100, "priority")]:
        assert review(fixture(n)) == {"total": n, "advisory": label}


def test_missing_or_unsupported():
    assert "total" not in review({})
    for change in [{"verified": False}, {"evidence": " "}, {"points": None}]:
        data = fixture(100)
        data["demand"].update(change)
        assert review(data) == {"advisory": "unverified", "missing": ["demand"]}


@pytest.mark.parametrize("bad", [True, 21, -1, 1.1, "10"])
def test_invalid(bad):
    with pytest.raises(ValueError):
        review({"demand": {"points": bad}})
