# Estate review additions. No network, execution, scheduling or publication.
# Sources: 2136841967397146639 (30-day horizon only), 2136918523050127428
# (service selection), 2136804797403861480 (reuse), 2136883882444394642 (3 Cs).
_PATHS = {
    "devon": (
        "Council reviewers",
        "time to a verified decision",
        "Internal automation demonstration",
    ),
    "tqo": (
        "Operators managing deadlines",
        "correct decisions per attempt",
        "Career readiness lesson sample",
    ),
    "nco-forge": (
        "Supply leaders",
        "correct record citations per attempt",
        "Interactive course exercise with fictional records",
    ),
    "roo-riff": (
        "Families and educators",
        "adult reviewer comprehension score",
        "Internal age-suitability review only",
    ),
    "clipops": (
        "Campaign editors",
        "accepted clips per licensed source",
        "Rights-cleared clipping package",
    ),
    "acx": (
        "ACX story editors",
        "continuity errors per scene",
        "Internal concept review only",
    ),
    "editforge": (
        "Editors",
        "minutes per accepted edit",
        "Editing demonstration using cleared assets",
    ),
    "revenue": (
        "Small business operators",
        "minutes saved per verified run",
        "Scope a $750 workflow pilot with a measured baseline",
    ),
    "career": ("Applicant", "verified qualifications per role", "Private review only"),
    "publishing": (
        "Readers",
        "unresolved factual edits per chapter",
        "Editorial sample subject to owner approval",
    ),
    "infrastructure": (
        "Maintainers",
        "observed failed checks per run",
        "Internal reliability review only",
    ),
}
_CLIPS = {
    (
        "tqo",
        "TQO_00A",
        "421a80548cb1e7e1d5c87a06b2fb346e7321b3512c356e6da0e9bff1e618bffe",
    ): 0,
    (
        "nco-forge",
        "NCO_00A",
        "b6a975f7fe866347603145d3f7f7f24b8455a2e7337d9f26adb8a98ab13886a0",
    ): 1,
}
_CUES = [
    {
        "Expressionism": [
            "Friday’s report is due.",
            "A client wants a draft Thursday. What moves?",
        ],
        "Sci-Fi Fantasy": [
            "Keep the final date in view.",
            "Find Friday on the calendar.",
        ],
        "Cel Animation": [
            "Read the request again.",
            "Did the client ask for a different final date?",
        ],
        "Psychedelic Punk": [
            "Name the extra deliverable.",
            "Which version needs to be ready at noon?",
        ],
        "Pop Art Anime": ["Make the call.", "Move the final or add a draft deadline?"],
        "Retro Sci-Fi": [
            "Check both dates.",
            "Which date belongs to each deliverable?",
        ],
        "Comic Anime": [
            "Thursday draft. Friday final.",
            "Can you name both deliverables from memory?",
        ],
        "Digital Painting": ["Confirm it in writing.", "Who owns each deadline?"],
    },
    {
        "Expressionism": ["Six binders requested.", "Can you prove all six arrived?"],
        "Sci-Fi Fantasy": [
            "Start with the request.",
            "Which record would prove delivery?",
        ],
        "Cel Animation": [
            "Read the movement log.",
            "Does movement prove somebody signed?",
        ],
        "Psychedelic Punk": [
            "Separate the counts.",
            "Six requested. Four moved. How many signed for?",
        ],
        "Pop Art Anime": [
            "Give your update.",
            "Which number can you confirm with a signature?",
        ],
        "Retro Sci-Fi": ["Check the receipt.", "Which count has a matching signature?"],
        "Comic Anime": [
            "Two signed. Trace the others.",
            "Which record would close the gap?",
        ],
        "Digital Painting": [
            "Brief the section.",
            "Four moved. Two signed for. Two still open.",
        ],
    },
]


def _review(p):
    if p["status"] != "draft":
        return {"disposition": p["status"]}
    w = p["workflow"]
    unit = p["unit"]
    audience, metric, offer = _PATHS[unit]
    concept = p.get("concept")
    hook = {
        "callout": audience,
        "credibility": w["check"],
        "curiosity": "What could change the decision on “" + w["title"] + "”?",
        "payoff": "Show the checked result. Withhold unsupported claims.",
    }
    style = None
    if concept:
        style = {
            "name": concept[0],
            "palette": concept[1],
            "direction": concept[2],
            "scope": "Review inset only. Preserve faces, hands, captions, records and cards.",
        }
    ix = _CLIPS.get((unit, p["item"], p["version"]))
    if ix is not None and w["group"] == "Teaching and courses":
        hook.update(
            credibility=[
                "Client request and Friday calendar",
                "Fictional request, movement log and signatures",
            ][ix],
            payoff=[
                "Add the Thursday noon draft. Keep Friday final.",
                "Four moved. Two signed for. Arrival remains unconfirmed.",
            ][ix],
        )
        title, cue = (
            _CUES[ix][concept[0]] if concept else next(iter(_CUES[ix].values()))
        )
        number = list(_CUES[ix]).index(concept[0]) if concept else 0
        hook.update(title=title, curiosity=cue, second=5 * number)
    if w["desk"] in ("Private", "Finance", "Reliability", "Security") or unit in (
        "career",
        "infrastructure",
        "roo-riff",
    ):
        offer = "Internal review only"
    return dict(
        cycle=dict(
            objective=w["title"],
            measure=metric,
            days=[0, 7, 14, 21, 28, 30],
            test="Record baseline, compare like inputs weekly, retain only verified improvement at day 30.",
        ),
        offer=offer,
        prompt=dict(
            source="prompts.chat",
            reuse=p["source"],
            desk=w["desk"],
            instruction="Review "
            + w["title"]
            + " for "
            + audience
            + ". "
            + w["check"]
            + " Return evidence, unresolved items and one next action.",
            gate="Match existing approved resources first. Test any new candidate offline with redacted inputs. No imports.",
        ),
        hook=hook,
        style=style,
    )


def _plans(plans):
    for p in plans:
        if p["status"] != "reuse":
            p["review"] = _review(p)
        yield p
