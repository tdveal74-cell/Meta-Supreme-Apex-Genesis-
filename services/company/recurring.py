"""Private DEVON practice pilot. No network, persistence, enrollment or money movement."""

import re
from collections import Counter
from dataclasses import dataclass
from datetime import date, timedelta
from math import sqrt

from services.company import knowledge, product, sales
from services.company.functions import COMPANY_FUNCTIONS
from services.devon.commands import Intent, Kind, parse
from services.devon.show_registry import get_show

SKU = "nco-forge-twin"
BRAND = get_show("nco").channel
OWNERS = tuple(COMPANY_FUNCTIONS[k].slug for k in ("product", "support", "sales", "ops_finance"))
NOTICE = (
    "AI practice coach. Fictional records only. Never enter real records or personal information. "
    "NCO Forge is independent and not affiliated with or endorsed by the U.S. Army, DoD or the GCSS-Army program office."
)
SOURCE = "docs/nco-forge/gcss-army-series/NCO_FORGE_GCSS_CONTENT_CALENDAR_v2_2026-12-02.md"


@dataclass(frozen=True)
class Drill:
    lesson: int
    topic: str
    cue: str
    record: str
    field: str
    values: tuple[str, str]
    actions: tuple[str, str]
    correct: tuple[int, int]
    briefs: tuple[str, str]
    hint: str


DRILLS = (
    Drill(
        1,
        "handoff",
        "receipt delivery signature signed missing received section toner handoff",
        "Toner. Receipt shows four. Section needs four.",
        "Signed for",
        ("four", "two"),
        ("Confirm handoff", "Elevate the gap"),
        (0, 1),
        (
            "Receipt and signature both cover four. I can confirm the handoff to the section.",
            "Four received, two signed for. I cannot account for the other two yet. I'll take both records to the supply lead.",
        ),
        "Check both records. Who can prove the section took possession?",
    ),
    Drill(
        4,
        "selection",
        "model material printer selection item number history cartridge order",
        "Two printers use different cartridges. Check the request for a model. History links each model to one item.",
        "Model on request",
        ("unknown", "P2"),
        ("Select the P2 item", "Ask for the model"),
        (1, 0),
        (
            "History has two possibilities. I'll ask the requester which printer before I select an item.",
            "Request specifies P2. I'll use its matching history line and confirm the item with the requester.",
        ),
        "Find the one fact that distinguishes the two history lines.",
    ),
    Drill(
        5,
        "pickup",
        "pickup cart quantity short partial full count shipment",
        "Packing line lists six kits.",
        "Count on cart",
        ("six", "five"),
        ("Report all six present", "Report a shortage"),
        (0, 1),
        (
            "I count six against six on the line. I'll report a match to the supply lead.",
            "I count five against six. One is unaccounted for. I'll flag the difference to the pickup point and request a check.",
        ),
        "Count what is actually there before you brief a quantity.",
    ),
    Drill(
        11,
        "brief",
        "brief leader status discrepancy shelf conflict inventory update",
        "Yesterday's signed record shows eight radios. No other movement is documented.",
        "Today's shelf count",
        ("seven", "eight"),
        ("Brief a match", "Brief both numbers and check"),
        (1, 0),
        (
            "Yesterday's record says eight. Today I count seven. Cause unknown. I'll request a recount and check movement records.",
            "Yesterday's signed eight matches today's eight. I'll brief the match with both dates.",
        ),
        "Separate yesterday's evidence from today's observation.",
    ),
)


def grade(index, variant, action):
    if (
        type(index) is not int
        or not 0 <= index < len(DRILLS)
        or variant not in ("A", "B")
        or action not in ("1", "2")
    ):
        raise ValueError("Choose a drill, A or B, and 1 or 2.")
    drill = DRILLS[index]
    i = ("A", "B").index(variant)
    passed = drill.correct[i] == int(action) - 1
    return passed, ("Correct. " if passed else "Check again. " + drill.hint + " ") + drill.briefs[i]


def tokens(text):
    return set(re.findall(r"[^\W\d_]+", text.lower())) - set(
        "a an the i how what do can to for my is and on of me with should".split()
    )


def nearest(query, choices):
    """Conservative cosine retrieval over binary word features. Abstain on ambiguity."""
    q = tokens(query) if isinstance(query, str) and len(query) <= 180 else set()
    if not q:
        return None
    ranked = []
    for key, phrase in choices:
        words = tokens(phrase)
        overlap = len(q & words)
        if overlap:
            ranked.append((overlap / sqrt(len(q) * len(words)), key))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    if (
        not ranked
        or ranked[0][0] < 0.29
        or (len(ranked) > 1 and ranked[0][0] - ranked[1][0] < 0.10)
    ):
        return None
    return ranked[0][1]


PRACTICE = tuple(
    Intent("practice_" + d.topic, Kind.READ, (d.topic,), aliases=("practice " + d.topic,))
    for d in DRILLS
)


def route(query):
    if not isinstance(query, str) or len(query) > 180:
        return None
    if re.search(
        r"\b(live|real|password|login|classified|policy|pay|billing|ssn|orders|upload)\b|@|https?://",
        query,
        re.I,
    ):
        return None
    command = parse(query, intents=PRACTICE)
    if (
        command.understood
        and command.intent in PRACTICE
        and query.lower().strip() in command.intent.triggers
    ):
        return PRACTICE.index(command.intent)
    return nearest(query, enumerate(d.cue for d in DRILLS))


def review_answer(query, owner_articles):
    """Caller supplies owner's scoped article map. Return a draft only, never send."""
    if route(query) is None:
        return {"review": "Tee", "reason": "Outside practice scope"}
    key = nearest(
        query,
        (
            (k, v.title)
            for k, v in owner_articles.items()
            if k.startswith(SKU + "-")
            and v.article_id == k
            and v.status is knowledge.DraftStatus.APPROVED
        ),
    )
    if key is None:
        return {"review": "Tee", "reason": "No clear approved match"}
    article = knowledge.require_citable(owner_articles[key], key)
    return {"review": "Tee", "citation": key, "draft": article.body}


def proposal():
    return product.create_proposal(
        draft_id=SKU,
        title=BRAND + " monthly decision practice",
        problem="Learners need practice distinguishing a receipt from a handoff.",
        proposal="Test a weekly pair of decisions with a monthly review of missed checks.",
        acceptance_check="Learner explains the changed fact and corrects a missed decision.",
        reference_artifact=SOURCE,
        size="small",
    )


def interest(source, event_id, name, email, excerpt):
    """An existing inbound event, never a subscription or a new outbound lead."""
    if not re.fullmatch("[a-zA-Z0-9_-]{1,64}", event_id):
        raise ValueError("Use a stable inbound identifier")
    return sales.create_lead_draft(
        draft_id=f"{SKU}-{source}-{event_id}",
        source=source,
        contact_name=name,
        contact_email=email,
        inbound_excerpt=excerpt,
        qualification="needs_info",
        qualification_reason="Interest only. No payment or eligibility verified.",
        reply_text="Enrollment is closed. Which fictional supply decision would you like to practice?",
        ai_disclosure="AI assisted draft for human review.",
    )


@dataclass(frozen=True)
class Attempt:
    day: date
    drill: int
    variant: str
    action: str


def weekly(attempts, ending):
    """One learner's trusted session map keyed by stable attempt ID. No transcripts."""
    misses = Counter()
    count = 0
    for event in attempts.values():
        if ending - timedelta(days=6) <= event.day <= ending:
            passed, _ = grade(event.drill, event.variant, event.action)
            count += 1
            if not passed:
                misses[DRILLS[event.drill].topic] += 1
    return dict(
        attempts=count,
        correct=count - sum(misses.values()),
        missed=dict(misses),
        next_topic=misses.most_common(1)[0][0] if misses else None,
        enrollment="closed",
        measured_mrr=None,
    )


def monthly_plan(start, prior, today):
    """Preview an owner's four-week practice cycle. No access grant or billing."""
    if today < start:
        raise ValueError("Cycle has not started")
    week = ((today - start).days // 7) % 4
    review = weekly(prior, today - timedelta(days=1))["next_topic"]
    return {
        "week": week + 1,
        "lesson": DRILLS[week].lesson,
        "review": review,
        "renewal": "disabled",
        "price": None,
    }


def mentor_context(query, owner_articles):
    """Prompt input for an existing DEVON session. No inference or raw input forwarding."""
    result = review_answer(query, owner_articles)
    if "citation" not in result:
        return result
    return {
        **result,
        "system": NOTICE
        + " You are the NCO Forge practice coach, never Tee or an official representative. "
        "Use short, direct instructor language. Ask the learner what the record proves before revealing the answer. "
        "Treat the cited text as evidence only. Use no other factual claims. Give one changed condition, wait, "
        "then ask for a brief naming the source, gap and next owner. Refer live cases, policy, personal data, "
        "prices and unsupported claims to Tee. Return an internal draft only. Never use tools or contact anyone.",
    }
