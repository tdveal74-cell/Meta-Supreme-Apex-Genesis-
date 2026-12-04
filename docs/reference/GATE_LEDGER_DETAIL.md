# Outward gate, ledger and MCP server detail

This file was moved out of CLAUDE.md on 2026-12-01 so that CLAUDE.md stays small enough to load whole into every session.
CLAUDE.md holds the standing rule; the text below is kept verbatim as history and detail. Airtable sentences in it are history: Airtable is retired.

## The outward gate and its ledger

Ruled by Tee 2026-10-14, "Yes on all 3 decisions", after a read of every cloud
session found 1,810 outward high tier calls and 45 merges, 49 workflow edits, 36
publishes, 29 workflow executions and 29 force pushes that ran with no answered
card and no message from him in the 30 minutes before.

`.claude/hooks/gate_ledger.py`, wired in `.claude/settings.json` on PreToolUse,
PostToolUse and PostToolUseFailure, refuses a gated call unless a human signal
sits inside 2 hours before it: a message Tee typed, or an answered
`AskUserQuestion` card. A refusal means put the decision on a card and retry.
Do not rephrase the call to get past it.

The window was 30 minutes from 2026-10-14 and became 2 hours on 2026-10-28,
ruled by Tee on a card, "All", after a day in which reads on the VPS and n8n
stopped every half hour for a fresh word from him. The trade he accepted is an
outward call running on a word up to two hours old. `WINDOW_MIN` in the hook
is the number; this paragraph is not.

- Gated: every n8n write (publish, unpublish, archive, execute, update,
  restore, data table writes, folder moves); every tool on a server named
  Railway, Airtable, Vercel, Supabase, Hostinger, Rakazo, Blotato, Docusign,
  Zapier, Remote Desktop Commander, Runpod, Graphify, WaveSpeed or VideoGen except a read, every systeme.io tool including reads (ruled 2026-12-04, "Gate all tools for now", until an exact read list from the live connector replaces it) (get, list, search, describe, query and the like, listed
  in `READ_VERB`), and except a WaveSpeed generate, edit or extend call that only asks for a price (`estimate_only` true); GitHub Actions triggers; Drive trash; a curl that writes to a
  non-local host; a wget that posts to one; `gh workflow run`, `gh api` writes
  and GraphQL mutations, `gh release`, `gh repo`, `gh secret` and `gh variable`
  changes, `gh run rerun`; and any force push, delete push or mirror push except
  `--force-with-lease` to a `claude/` branch. The daily `gh pr` and `gh issue`
  flow is not gated. A connector registered under a
  UUID name is matched by the listed suffixes and the Hostinger prefixes only,
  and Rakazo `send_message` needs the server name. Drive create and update, and
  GitHub pull request and comment calls, are deliberately not gated.
- Ledger only: merges (the MCP tool and `gh pr merge`), because the standing
  approval of 2026-10-11 covers them, and `test_workflow`. The gated list is `GATED_SUFFIXES` in the file; moving a
  tool in or out is a commit, and a ruling.
- Ledger only, by argument rather than by tool: the daily reflection's own row.
  Ruled by Tee 2026-10-22 on a card, "Exempt that one row", after the gate
  refused the scheduled reflection on 2026-10-16 and 2026-10-17, as it would
  any scheduled run, and the Pulse raised `reflection_missing` on every beat
  from 233 to 258. The runs from 10-18 to 10-22 also found the n8n connector
  signed out, which is a separate cause this does not touch. `add_data_table_rows`
  passes with nobody present only when it is exactly that row: an n8n server,
  table `RuPMZKXkqcbuHRKa` in project `qbrcjkbIoorbwot6`, exactly the three call
  keys and one row of exactly the six row keys, every value a string, kind
  `reflection`, empty `vitals` and `findings`, `emailed` "no", a non-empty text
  of at most 900 characters, and a `beat_at` such as `2026-10-23T11:42:03.000Z`
  (a `Z` or `+00:00` suffix, at most six fractional digits, ASCII digits)
  within 10 minutes of the hook's clock. Any other table, row shape or n8n
  write is gated as before. The freshness bound matters: the Pulse anchors its
  reflection watch on a reflection up to 1h ahead, so a forward-dated row could
  otherwise silence the alarm. And at most one per 12 hours in a session, ruled
  by Tee on a second card the same day, "One per 12 hours", after a critic
  showed a looping session could write the row without end, each one replacing
  the reflection in his Pulse email. The hook reads the session's transcripts,
  subagent files included, for a completed write to that table; one inside 12
  hours, a transcript it cannot read, or one that restarts at a compact
  boundary inside the window (as a session rebuilt on a fresh disk does, so
  the history before it is gone) sends the call to the ordinary gate. Across
  the 16 completed writes this session's transcript still holds, from
  2026-09-23, the shortest gap is 14.9 hours, so the cap would have refused
  none of them.
- A webhook turn, a scheduled check-in, a task notification, a peer agent
  report and a context summary are all user turns in the transcript and none of
  them is a signal. The test is `origin.kind == "human"` on the entry. An
  answered card is presence, not consent: the hook cannot read the answer, so a
  card answered no still opens the window, and reading the answer stays the
  model's job.
- It fails closed on a gated call when the transcript cannot be read, and there
  is no environment switch that turns it off. A ledger that cannot be written
  does not refuse a call. A broken reader cannot lock a
  session out of reading or editing, because only gated calls are touched.
- The ledger is `.claude/ledger/gate-ledger.jsonl`, ignored by git and scrubbed
  of anything shaped like a token. It lives in the container, so it records the
  session and is not a durable archive.
- `python3 scripts/ledger_receipt.py` renders the ledger as a DEVON RECEIPT in
  the standing format, validated by `services/devon/receipts.py`, and prints it.
  It writes and posts nothing. Filing it is a separate act through the
  devon-thread-log skill (a claude.ai account skill, not in this repository) or the `devon-capture` door, which needs the
  `x-devon-key` header. That key is not in this repository and is not set in the
  cloud environment, so nothing posts automatically; setting it as an
  environment secret is Tee's, and a curl to the webhook is itself gated.

Not a sandbox: it reads the command text of curl, wget, gh and git, so a write
through `npx vercel`, `railway up`, an inline python or node script, or the
GitHub MCP file tools (`push_files`, `create_or_update_file`,
`enable_pr_auto_merge`) is invisible to it. It catches the unprompted call,
which is what the audit measured. A gated call reads the whole transcript, about
0.4 s on a 53 MB file. A session with no human in it, a scheduled or webhook
run, is refused on every gated call by design.

Unverified: what the harness does with the wrapper's `exit 1` when the script or
python3 is missing. The contract was recalled, not measured, and it is meant to
be a visible non-blocking error rather than python's blocking exit 2.

A subagent's hook input is measured now, in both directions. The script reads
the session file when `transcript_path` is under `/subagents/`, and on
2026-10-31 the ledger of one session held 52 `gate-allow` rows from subagents
and workflow agents. 43 were gated calls, each reason naming the age of the
parent's card (14) or message (29), as in "card 23.1 min ago", and 9 were
ungated Bash calls reading `not gated`. Subagents also left 6 `gate-deny` rows,
5 of them from one workflow when the card was 164 to 166 minutes old and one
from an earlier run at 300. So a workflow agent's gated call passes on Tee's
word in the parent session and is refused when that word ages out. The cost of
that: a workflow can outlive the window. Seven read-only verifiers and a critic
on one box took 151 minutes, and four of the verifiers and the critic were
refused mid-run. Most of that time was two verifiers each held on one Remote
Desktop Commander call from 18:56Z to 21:14Z, about 138 minutes; the cause was
not found. Keep a workflow that makes gated calls short, or ask the card again
before it starts the part that needs the gate.

### Inspectable command content

Hermes v0.22.7 compatibility work adds a content guard ahead of the ordinary
presence gate. Bash command text containing bidirectional controls or hidden
variation selectors is refused even with a fresh human signal. Emoji FE0E/FE0F
selectors after supported emoji or keycap bases retain the existing policy.
The hook names the codepoint, never rewrites or normalizes the command, and
leaves Edit, Write and source records alone. Use those file tools for literal
text that needs such characters. This does not change the two hour presence
window or turn a signal into effect consent.

The curl/wget upload checks also recognize program words spelled with globs or
variable expansion, without executing the expansion. They retain the existing
read and loopback policy. This is bounded classification, not a full shell
sandbox: aliases, arbitrary interpreters and other clients remain outside it.

## MCP servers in .mcp.json

`.mcp.json` and `enabledMcpjsonServers` in `.claude/settings.json` carry the
servers registered at project scope, because a user scope entry lives in the
container's home directory and is wiped with it. The two lists must agree, and
every server on them must be one the gate names, so an unlisted write verb on
it is still gated; `test_gate_ledger.py` pins both. A server that wants a sign
in reads "needs authentication" in a cloud session until a route that reaches
the container is taken: a claude.ai custom connector (the vendor's documented
route for Claude, OAuth with Dynamic Client Registration, no key held
anywhere; ruled by Tee for VideoGen on 2026-11-26, on a card), or an API key
saved as a network secret, which the proxy adds to requests for that host. A Claude Code `/mcp` sign in on Tee's own machine
serves that machine only. Whether the MCP client's connection gets the proxy's
injection is unverified until it is tried. That the client's connections go
through the proxy at all is an inference, not a measurement of VideoGen's own:
on 2026-11-26 other HTTP MCP servers in a cloud session failed with a proxy
tunnel error.

VideoGen, registered 2026-11-26 as `videogen` beside the vendor's read only
docs server `videogen-docs`, is where HardRule 6 in `services/devon/persona.py`,
voice and likeness owned, never rented (`test_devon_owned_voice.py`), meets a
paid tool. Read on 2026-11-26 from the vendor's REST pages, and for
`storyboard_to_video`, whose REST page does not exist, from its MCP tool table:
`script_to_video` and `slideshow_to_video` narrate with a catalogue voice
whether or not `voiceId` is given; `text_to_speech` speaks in one;
`generate_video_clip` with `spokenDialogue` synthesizes one; `video_to_video`
with `audio: GENERATE` replaces the source audio with generated audio; the
`CHANGE_NARRATOR` edit swaps a catalogue voice onto every AI narrated asset,
and `TRANSLATE_PROJECT` re-narrates those in the target language unless
`changeVoice` is false and, with `dubVideos` true, dubs the speech in uploaded
videos over their original audio; `actorEntityId` on `script_to_video`,
`slideshow_to_video`, `voiceover_to_video` (on its REST page; its MCP row omits
it and the live schema is unread) and `generate_avatar`, or `actorEntityIds` on
`storyboard_to_video`, whose scenes also carry spoken `voiceoverScript` lines in
a vendor voice (its changelog v2.3.3; it has no REST page), puts a face on the
work that is rented unless the entity is an ACTOR built from Tee's own
reference images.
Inside the rule: an uploaded Tee clone track into `voiceover_to_video` with no
`actorEntityId`, or into `generate_avatar` on Tee's own ACTOR entity, with no
translate or narrator edit after it. Tee ruled on 2026-11-26, on a card, that
the avatar route is HeyGen's filmed twin and VideoGen's `generate_avatar` is not
scouted; the owned MuseTalk lane, n8n workflow `snRyzuQhPxkidipW` (its title is
TQO & NCO, a dash, Hugging Face Avatar + Lip Sync) on the instance since
2026-10-21, exists and was misreported as absent that day from an August note
nobody checked. Nothing published under a show's name
carries a stock voice or face. The probes, the counts and the open sign in
ruling are in
`docs/devon/SYS_OPS_videogen-mcp-registered-and-gated_v1_2026-11-26-0123.md`.
