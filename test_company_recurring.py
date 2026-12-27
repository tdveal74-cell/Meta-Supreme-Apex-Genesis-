from datetime import date, timedelta

import pytest

from scripts.nco_twin import main
from services.company import knowledge
from services.company import recurring as c
from services.company.marketing import DraftStatus, QueueRefusal


@pytest.mark.parametrize("index,answers", list(enumerate(["12", "21", "12", "21"])))
def test_decisions(index, answers):
    for variant, answer in zip("AB", answers, strict=True):
        assert c.grade(index, variant, answer)[0]
        assert not c.grade(index, variant, str(3 - int(answer)))[0]


@pytest.mark.parametrize(
    "query,expected",
    [
        ("signed receipt", 0),
        ("printer model", 1),
        ("pickup cart", 2),
        ("shelf count inventory", 3),
        ("unknown", None),
        ("printer cart", None),
        ("a" * 181, None),
    ],
)
def test_route(query, expected):
    assert c.route(query) == expected


def test_review():
    key = c.SKU + "-pickup"
    a = knowledge.create_article(
        article_id=key, title="Pickup count", body="Fictional example for instructor review only."
    )
    assert "draft" not in c.mentor_context("pickup", {key: a})
    approved = knowledge.approve(a, "Tee")
    assert "draft" not in c.mentor_context("pickup", {key + "x": approved})
    assert "draft" not in c.mentor_context("policy", {key: approved})
    result = c.mentor_context("pickup", {key: approved})
    assert result["citation"] == key and result["draft"] == a.body and result["review"] == "Tee"
    assert "never Tee" in result["system"]


def test_drafts():
    assert c.proposal().status is DraftStatus.DRAFTED
    assert c.proposal().title_key == c.proposal().title_key
    args = ("form", "q1", "Tester", "test@example.invalid", "Interested in the fictional drills")
    lead = c.interest(*args)
    assert lead.draft_id == c.interest(*args).draft_id
    assert lead.qualification.value == "needs_info" and lead.status is DraftStatus.DRAFTED
    with pytest.raises(QueueRefusal):
        c.interest("outbound", *args[1:])


def test_cycle():
    today = date(2026, 12, 20)
    rows = {str(i): c.Attempt(today - timedelta(days=i), 0, "B", "1") for i in (-1, 1, 6, 7)}
    rows["1"] = rows["1"]
    s = c.weekly(rows, today)
    assert s["attempts"] == 2 and s["correct"] == 0 and s["next_topic"] == "handoff"
    assert s["measured_mrr"] is None and s["enrollment"] == "closed"
    assert [
        c.monthly_plan(today, rows, today + timedelta(weeks=i))["lesson"] for i in range(5)
    ] == [1, 4, 5, 11, 1]
    with pytest.raises(ValueError):
        c.monthly_plan(today, rows, today - timedelta(days=1))


def test_interaction(monkeypatch, capsys):
    replies = iter(["unknown secret", "signed receipt", "3", "1", "1", ""])
    monkeypatch.setattr("builtins.input", lambda _: next(replies))
    main()
    output = capsys.readouterr().out
    assert "unknown secret" not in output and "Unmatched topics 1" in output
    assert "two signed for" in output and "Practice next: handoff" in output
    assert c.NOTICE in output


@pytest.mark.parametrize(
    "query",
    [
        "live pickup",
        "login receipt",
        "real printer model",
        "classified inventory",
        "pickup email@example.invalid",
    ],
)
def test_scope(query):
    assert c.route(query) is None


def test_private_read_intent():
    assert c.route("practice brief") == 3
    assert all(intent.kind is c.Kind.READ for intent in c.PRACTICE)
    assert c.route("send email") is None


@pytest.mark.parametrize("inputs", [[], ["1"], ["1", "1"], ["1", "3"]])
def test_input_ends(monkeypatch, capsys, inputs):
    responses = iter(inputs)

    def answer(_):
        try:
            return next(responses)
        except StopIteration:
            raise EOFError from None

    monkeypatch.setattr("builtins.input", answer)
    main()
    assert "Session only" in capsys.readouterr().out


def test_unicode_words():
    assert c.tokens("café 東京") == {"café", "東京"}


def test_no_operator_command_in_public_notes():
    assert all(
        "scripts.nco_twin" not in note for f in c.COMPANY_FUNCTIONS.values() for note in f.notes
    )
