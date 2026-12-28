# CLAUDE.md

Project memory for Meta Supreme Apex Genesis. Read this first, then load the
`steward` skill before touching CI or a PR.

Long form history and detail moved out of this file on 2026-12-01 (ruled by Tee on a card, "All, as two PRs"). This file holds each standing rule and a pointer. The moved text is verbatim in `docs/reference/`: `JEV_ROUTER.md`, `CI_AND_ESTATE_HISTORY.md`, `GATE_LEDGER_DETAIL.md`, `SKILLS_PROVENANCE.md`, `PROCESS_HISTORY.md`.

## DEVON Executive Mandate V2

Apply once within the assigned scope. V2-EER • In scope prioritize cleared revenue and employment concurrently,
then enterprise reliability, flagship quality and repeatable delivery.
Reuse the existing private Engineering Evidence Register ID per outcome.
Link problem, owner and AI roles, architecture, failure tests, before/after,
cost, net, independent QC, portfolio hold, interview lesson and next check
in authorized handoffs only. No extra writes, notices or model calls. A lead, checkout, promise or
successful workflow does not prove payment. Require buyer authority, budget
and settlement evidence before qualifying an opportunity. Count an upgrade
credit once per order. Never use these priorities to expand a task.

Keep the current owner, Director holds, tighter gates, silence rules and
spending limits. Reuse existing work. Verify the published version, evidence
and pending outcome before retrying. Require independent checks. Distinguish
a proposal, deployment, verified delivery and cleared payment. Report the
remaining decision and stop condition. A review receipt grants no permission
to spend, publish, contact people or change production.

## DEVON follow-through v1

Apply once per task across all loaded skills. Before acting, check the owner, active runs and prior evidence for this task and input version. Reuse verified results. If a write may already have succeeded, check its destination before retrying. Continue authorized work through verification, trying safe alternatives when blocked. On resumption, use the last verified state, remaining question, next permitted check and stopping condition. Pending is unresolved. Use existing notifications or allowed checks only. Stop at verification, cancellation, replacement, an explicit limit or a genuine blocker. Continue independent work while awaiting decisions. Report material changes concisely without duplicate requests. Preserve task-specific output, silence, approval and budget rules. This grants no new authority, spending or background runs.

## DEVON Ultra Meta v1

Apply [the shared brief](ULTRA_META.md) once within the existing Follow-Through task for DEVON, Council, skills and automation work. Use its DBI1 audience review inside AA1 for content planning, packaging, offers and SGIA feedback. Use its AA1 section for open creative decisions only. Inherit a matching review across roles, skills and retries. Use the same brief for proposal-only devon-rsi routing. Keep manual-only tools, independent checks and existing release gates intact.

## The first law: check before you claim

Ruled by Tee 2026-09-06, after a single night produced five assertions that a
cheap check would have caught. This governs everything below it.

**Do not state anything as fact when a check is available and you have not run
it.** Not "probably", not "should be", not a number you remember. Either verify
it or label it unverified. "Unverified" is always an acceptable answer here;
a confident wrong one never is.

The failure mode is not guessing in the abstract. It is asserting when the
check was cheap and sitting right there:

| what was claimed | what it cost to check | what was true |
|---|---|---|
| "the system prompt is not in this repository at all", written three times | opening one file | it is in `validate_and_plan.js` and already carried the rule |
| digits either side of a dash mean a range, so rewrite it | one test case | "120 [dash] 30% above my last one" became "120-30%", a fabricated number |
| the quadratic regex is fixed | re-running the timing | it was not; the per-line rewrite only moved the backtracking |
| thirteen webhook paths take the key | reading the webhook nodes | fifteen, and the miss was an ACTIVE door |
| the capture tokens are a security finding | working out the blast radius | they are a deliberate design, and the flag was withdrawn |

Rules that follow from it:

- **Read the file before saying where something lives.** A path is not a memory.
- **Count from the estate, not from the lane.** That count has now been wrong
  twice in the same direction, eleven then thirteen, because it was taken from
  a dependency list instead of from the workflows themselves.
- **A fix is not fixed until it is re-measured.** Reproduce the failure, apply
  the change, show the same measurement clean. Three of the entries above
  passed every gate the estate had and were still wrong.
- **Never widen a rule on speculation about intent.** If a transformation could
  change a number, a name, a path or a line of dialogue, refuse instead. A
  refusal costs a retry; a wrong guess lands unread in Tee's Drive.
- **Grade your own findings before raising them.** Work out the actual blast
  radius. Over-calling a finding spends Tee's attention and is its own error.
- **Green is not correct.** CI passed on every one of those. Tests do not read
  the artifact; a human or an executed adversarial case does.
- **Never predict from a number your own action changed.** Found 2026-09-23,
  against the paragraph below that was written to prevent it. A prediction was
  made from `lastEmailed` at 2026-09-19T16:00Z while the session's own manual
  run six hours earlier had already moved it to 2026-09-22T22:25Z. Re-read the
  value out of the artifact, not out of the plan you made before you acted.
- **An n8n edit is a DRAFT until it is published, and the tool says success
  either way.** Call `publish_workflow`, then read the workflow back and check
  `activeVersionId` equals `versionId` and `activeVersion.sameAsDraft` is true.
  Found 2026-09-22, when `update_workflow` reported success over an untouched
  live workflow.
- **A green watchdog means no refusal inside its window, never that the outage
  is over.** Compare the window with how often the watched lane actually calls
  the provider before reading green as recovery. Found 2026-09-22, from
  `TQO FINAL V5` execution 679.

When a check genuinely cannot be run here, say so with the reason and name who
can run it. The 2026-09-06 rotation negative test is the model: the network
policy blocked it, that was stated plainly rather than papered over, and Tee
ran it himself and got the 401.

## What this is

An intelligence operating system, not a chatbot. A FastAPI service under
`app/` and `services/`, a Next.js workspace under `apps/web` and
`packages/ui`, PostgreSQL 16 with pgvector, Alembic migrations under
`database/`. Agents recommend, humans decide: every WRITE or HIGH_IMPACT tool
call is human gated.

Orientation docs, in the order worth reading them: `ARCHITECTURE.md`,
`RUNBOOK.md`, `OPERATING.md`, `docs/devon/DEVON.md`. `docs/devon/INDEX.md`,
built by `scripts/build_devon_index.py --check`, is the way to find the newest
`SYS_OPS_*` doc on a topic; the dated `docs/devon/SYS_OPS_*` files are the
status record and the newest one on a topic supersedes the older ones. Stale
root docs moved to `docs/archive/`.

**Airtable is retired.** Tee ruled on 2026-10-21, restated 2026-11-26, that the
n8n data tables on the VPS (project `qbrcjkbIoorbwot6`) are the store. Every
Airtable sentence in the reference files is history. Never write to Airtable.

## Environment

The SessionStart hook (`.claude/hooks/session-start.sh`) runs on Claude Code
on the web and prepares everything below, so in a web session it is already
done. On a local machine the hook exits immediately and you do it yourself.

```bash
python3 -m pip install -r requirements.txt   # add --ignore-installed if the
                                             # Debian PyYAML shim blocks it
pnpm install --frozen-lockfile
export DEFAULT_AI_PROVIDER=mock EMBEDDING_PROVIDER=mock ENVIRONMENT=test
export PYTHONPATH=$PWD:$PWD/apps/api
export DATABASE_URL=postgresql+asyncpg://postgres:postgres@127.0.0.1:5432/meta_supreme
export TEST_DATABASE_URL=postgresql+asyncpg://postgres:postgres@127.0.0.1:5432/meta_supreme_test
```

PostgreSQL 16 binaries are in the image but there is no initialised cluster and
no pgvector, so a cold container needs
`apt-get install -y postgresql-16-pgvector` and an `initdb` before anything
touches the database.

The cluster lives at `/var/lib/pgtest`, not at the empty Debian skeleton in
`/var/lib/postgresql/16/main`. Pointing `pg_ctl` at the skeleton fails with
`could not access the server configuration file`, which reads like a broken
install and is not one. The cluster does not survive a container restart:

```bash
su postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D /var/lib/pgtest -l /tmp/pg.log start"
```

`ConnectionRefused` in the middle of a run is the cluster going away, not a
test failure. It shows up as a hundred or more collection ERRORs.

## Reproducing CI

CI is EIGHTEEN jobs, and on most pull requests you will see five. Count the jobs
from the `jobs:` keys of the files in `.github/workflows`, never from this
paragraph: `test_estate_reconcile.py::test_the_ci_job_count_is_counted_from_the_workflows`
pins the total and fails when a workflow file is named nowhere in this section,
so a new workflow moves this section in the same commit. Arrival dates and
incident stories are in `docs/reference/CI_AND_ESTATE_HISTORY.md`.

- `ci.yml`: five jobs, `standalone`, then `container` and `engine`, then `api`
  (ends with `ruff check .`), plus `dependency-audit`.
- `web-ci.yml`: one job, path filtered to the web workspace.
- `audio-ci.yml`: path filtered to the files that change what the speaker or
  microphone produces; runs `check:audio` and `check:capture` in real Chromium.
  Count the paths from the file.
- `panel-smoke-ci.yml`: path filtered to the control plane, command center and
  console surfaces and the API modules they read; read the paths from the file.
  Registers a throwaway account, so never point `SMOKE_API_BASE` at a deployed
  surface.
- `render-worker-ci.yml`: filtered to `deploy/render-worker/**`; argv and
  filter graphs and the HTTP contract, no pixel and no sample.
- `pulse-watchdog.yml`: `schedule` every three hours and `workflow_dispatch`
  only, so it never appears on a pull request. Red when the newest Pulse beat
  or an errored Heartbeat run is outside the window. Needs `N8N_VPS_KEY`; red
  with exit 2 when it is absent, on purpose.
- `provider-watchdog.yml`: `schedule` every three hours at :30. Red when a
  model provider is refusing calls (402 and 401 alarm, 429 is counted). Needs
  `N8N_VPS_KEY`. The script prints which lanes it cannot cover; do not edit a
  count by hand.
- `registry-check.yml`: daily 07:41Z. Runs `scripts/show_registry_seed.py --check`
  and goes red on drift. It never seeds: settling drift is a ruling. Needs
  `N8N_VPS_KEY`.
- `carousel-render.yml`: daily 12:13Z. Renders carousels for review, never
  posts. Needs `N8N_VPS_KEY`.
- `quality90-ai-review.yml`: pull requests only, filtered to the quality90
  paths. Offline: no model call and no write.
- `browser-worker-ci.yml`: pull requests and pushes to main, filtered to
  `deploy/browser-worker/**` and its service files; runs
  `deploy/browser-worker/validate.sh`. A skipped test or missing Chromium is red.
- `dependency-audit-daily.yml`: daily 05:23Z. Runs ci.yml's `dependency-audit`
  job exactly; `test_estate_reconcile.py::test_the_daily_audit_runs_what_the_ci_audit_runs`
  fails when the two differ in anything but names, so change both together.
  A red run is usually a new advisory, but an unanswered registry turns it red
  too: read the log before bumping a pin.
- `presence-image-ci.yml`: pull requests and pushes to main, filtered to
  `apps/presence/**`, `services/**` and the presence Dockerfile. Builds the
  image, imports the app, reads `GET /health`. Whether Railway builds that
  Dockerfile is a Railway setting: read `build.builder` from
  `get-service-config` before saying what production runs.
- `automation-registry-check.yml`: daily 08:17Z plus pushes that change the
  registry. Runs `scripts/automation_registry.py --check` against
  `registry/automations.json` (n8n workflows, this repository's workflow files
  and hook scripts). Needs `N8N_VPS_KEY` and full history, so
  `git fetch --unshallow origin` in a cloud session first.

Rules these produced, each with its story in the history file:

- A monitor that reads an artifact written before the failure it looks for
  reads healthy off a dead organ. Read the failure, not the last good row.
- Count credentials and nodes by enumerating the estate, never by opening the
  workflows a session can name. The estate sends all alerts on one SMTP
  credential, so one dead password silences every lane. Prove a mail credential
  by running the Heartbeat and reading `emailed` in `devon_heartbeat_log`, not
  from a credential dialog. A claim about a whole channel is checked against
  the whole channel (the mailbox is one search), not one lane's clock.
- A manual run of a rate limited lane spends the window you meant to watch it
  in, and proves the send path, not the schedule. Work out its clock first.
- A node that swallows a failure and then writes is worse than one that throws.
  Grade blast radius from the store, not from the branch that would take it.
- Do not pause a content trigger to quieten a provider outage: the watchdog
  reads failures, so a paused trigger reports OK over a dead pipeline. The
  noise is the signal, and a red job every three hours is the design.
- A new schedule only workflow can take about six hours to first fire and runs
  twenty to ninety minutes late after that. Prove the script with
  `workflow_dispatch`; wait two slots before calling it broken.

The standalone job runs with no database. `ci.yml` sets `PYTHONPATH` in its top
level `env:` block (line 14), so running with it unset is stricter than CI.
Regenerate the file list from the job, never by hand: it has drifted before.

```bash
env -u PYTHONPATH -u DATABASE_URL -u TEST_DATABASE_URL python3 -c "import standalone_api"
env -u PYTHONPATH -u DATABASE_URL -u TEST_DATABASE_URL python3 -m pytest -q \
  test_devon_rsi.py test_devon_rsi_ops.py test_devon_rsi_experiments.py \
  test_agent_evaluation.py test_agent_benchmarks.py \
  test_runtime_verification.py test_skill_evaluation_policy.py test_skill_curator_locks.py test_devon_schedule_policy.py \
  test_billing.py test_definition.py test_providers.py test_schedule.py \
  test_workflow_engine.py test_devon_hermes_expansion.py \
  test_devon_hermes_durable_followon.py test_devon_learning_loop.py \
  test_devon_operating_layer.py test_devon_editforge_execution.py \
  test_devon_data_tables.py test_devon_table_id_conversion.py \
  test_devon_provider_billing.py test_devon_spoken_input.py \
  test_devon_hermes_surface.py test_devon_receipts.py \
  test_devon_capture_enrichment.py test_presence_cartesia.py \
  test_presence_service.py test_presence_hearing.py \
  test_presence_livekit_publisher.py test_devon_owned_voice.py \
  test_devon_learning_context_honesty.py test_knowledge_graph.py \
  test_knowledge_graph_fixtures.py test_devon_scheduler_honesty.py \
  test_devon_scheduler_report_honesty.py test_devon_console_voice_honesty.py \
  test_n8n_telemetry.py test_devon_vision_path.py \
  test_devon_vision_fixture.py test_pulse_watchdog.py \
  test_devon_rule_ledger.py test_devon_wager.py test_devon_tqo_canon.py \
  test_provider_watchdog.py test_devon_show_registry.py test_show_registry_seed.py \
  test_devon_lesson_registry.py test_gate_ledger.py test_jev_route.py \
  test_ledger_receipt.py test_code_worker.py test_watch_long.py \
  test_mpt_shorts.py test_openmontage_installer.py test_ltx_build_graph.py \
  test_automation_registry.py test_agent_hq.py

python3 -m pytest -q --tb=short          # full api suite, needs the database
python3 -m ruff check .
pnpm --filter @meta-supreme/web typecheck && pnpm --filter @meta-supreme/web build
```

The dependency audit lane needs a tool the pinned closure does not carry, and
installing it can perturb that closure, so the hook leaves it out. Reproduce it
on demand, in a throwaway environment when you can:

```bash
python3 -m pip install pip-audit
python3 -m pip_audit --strict -r requirements.txt --progress-spinner off
python3 -m pip_audit --strict -r deploy/soul/requirements.txt --progress-spinner off
pnpm audit --audit-level=moderate
```

`pytest ... | tail` and `tsc ... | tail` report tail's exit code. A run with
154 errors exits 0 through a pipe. Redirect to a file and check `$?`.

ESLint is not configured here. `next lint` drops into its interactive setup and
exits non-zero, which looks like a lint failure and is not one.

**Run one suite at a time.** The standalone job run beside the full suite loses
timing assertions to CPU contention (`test_presence_service.py::test_interrupt_for_another_turn_acks_without_cancelling`
failed that way on 2026-09-17). Re-run alone before believing a timing failure.

The full failure catalogue with root causes lives in the `steward` skill.
Check it before inventing a new theory.

## Invariants that never get relaxed to make CI green

- `services/devon` stays effect free
- WRITE and HIGH_IMPACT tools require human approval
- Orphan effect intents refuse automatic retry; the intent commits durably
  before the adapter runs
- Receipts commit atomically with the lease fenced result
- Skill promotion is human gated; proposals dedupe by goal slug
- Materialize and spawn never auto run effects
- `deploy/soul/main.py` has no mutating routes. The one permitted non-GET is
  `POST /api/v1/soul/conflict-search`, which is a read only recall query, and
  it is allowlisted explicitly in `test_deploy_soul.py`
- No em or en dashes in `services/devon/*.py` or `docs/devon/*.md`.
  `test_devon_integrity.py` enforces it. Restructure the sentence, do not swap
  the punctuation

## Adding a migration

A new migration touches four places in `ci.yml`, not three: the two `for f in
001... ; do test -s` existence loops, the `assert revision == "<head>"`
inside the Python heredoc of the "Fresh Alembic deploy" step, and the `for f
in 002_workflow_runs ...` loop in the "same database" step that applies the
SQL scripts beside the Alembic build. The fourth arrived with 018 and this
paragraph said three until 019 counted from the file (2026-09-08), which is
the same miss the first law describes. It also touches two lists in
`conftest.py`: `_INCREMENTAL_SCHEMAS` and `_DATA_TABLES`, where FK order
matters. Miss either list and every test touching the new tables fails with
`relation "agent_..." does not exist`. Count the places with
`grep -n "<previous head>" .github/workflows/ci.yml` before editing, never
from this paragraph. `_DATA_TABLES` is the truncate list, so it only changes
when the migration adds a table; 021 added none and touched only the first.

Confirm the current head with `alembic heads`, never from a doc.

**An uncommitted migration turns one test red, and it is not a defect.** Found
with 021 on 2026-09-17. `test_estate_reconcile.py::test_the_deployed_head_is_
read_at_the_newest_successful_deployment` fails with `assert '020' == '021'`
while the new revision file sits in the working tree unstaged or uncommitted.
The two readers genuinely disagree at that moment: `_alembic_head()` globs
`database/migrations/versions` on disk and sees the new file, while
`_deployed_alembic_head` runs `git ls-tree` at a commit and does not. Commit
the migration and the test passes; 83 passed immediately after. Do not chase
it, and do not "fix" the test. It is measuring the right thing, which is that
the deployed head comes from the deployed commit rather than from your tree.

## Adding a module to services/devon

A new `.py` file there is three places, not one. The module itself, then a byte
identical copy under `deploy/soul/services/devon/`, then `__init__.py` in both
if the package exports it. `test_deploy_soul.py` builds its vendored map by
globbing the real directory, so a new module is required in the deployed copy
the moment it exists, and a drifted copy fails on bytes rather than on
behaviour. Found on 2026-09-17 by the full api suite and by nothing before it:
the standalone job, ruff and the module's own tests were all green while the
soul service would have shipped without the new rules. `test_devon_integrity.py`
also globs the directory, so the dash ban, the network import ban and the
`ast.parse` check apply the moment the file lands, and a doctrine module named
in its `DOCTRINE_MODULES` map must declare a `SOURCE` or `SOURCES` that names a
checkable origin.

Copy with `cp`, never by hand, and re-run `python3 -m pytest -q test_deploy_soul.py`.

## Ship discipline

Small PRs on the designated branch, draft first, full local validation before
every push. After a designated branch's PR merges, restart the branch from
`origin/main` under the same name. Close an arc with a dated
`docs/devon/SYS_OPS_*` status doc and a DEVON thread log receipt. A handover's
"CI green" is a claim: check the Actions history for the claimed head SHA. A
green Vercel preview is not production; load `deploy-readback` before saying a
surface is live. Tee's word in the session is the review of record (ruled
2026-09-09): a missing GitHub `reviewed` event is not a finding.

**Rulings go on an inline card, not in prose.** Ruled by Tee 2026-09-16, after
a session put a live outage, a merge question and four handed back items into
one paragraph and asked him to find the decisions in it. A card puts the
options beside each other with their costs and takes one tap; a paragraph asks
him to do the sorting. So every decision that is his to make is asked with
`AskUserQuestion`, the recommended option first, and each option's cost written
into its own description rather than into the text around the card. This
loosens nothing above it. His authorization to merge is still explicit and
still arrives from him; the card is how it is asked for, never a substitute for
having it.

Ruled again by Tee 2026-10-22, in chat: "All rulings on inline cards multiple
choice." A ruling is never a sentence in a report. A scheduled or webhook wake
has nobody to answer a card, so it holds the decision and asks it the next time
he is present.

**Merge approval is standing.** Ruled by Tee 2026-10-11, in chat: "You have my
approval to merge at all times." A session merges a PR it opened on its
designated branch once every GitHub Actions job on the head commit has passed,
there is no merge conflict and no review thread is waiting on it, with a merge
commit titled `Merge PR #N: <title>`. Vercel never gates (ruled by Tee
2026-11-01 on a card, "Merge; Vercel never gates"): a red preview is read and
named on the PR, a green one proves nothing about production. The grant covers
the merge and nothing else. Full local validation before every push, a fresh
critic before an arc closes and the deploy read-back after a merge still
apply, a red check is never merged past as a flake, and publishing an n8n
workflow, setting a variable or a secret and every other ruling go to him on a
card. The dated stories are in `docs/reference/PROCESS_HISTORY.md`.

## The outward gate and its ledger

Ruled by Tee 2026-10-14, "Yes on all 3 decisions". `.claude/hooks/gate_ledger.py`,
wired in `.claude/settings.json` on PreToolUse, PostToolUse and
PostToolUseFailure, refuses a gated call unless a human signal sits inside the
window: a message Tee typed, or an answered `AskUserQuestion` card.
`WINDOW_MIN` in the hook is the number (2 hours since 2026-10-28, ruled by Tee
on a card, "All"; it was 30 minutes). A refusal means put the decision on a
card and retry. Do not rephrase the call to get past it.

- Gated: every n8n write; every tool on a server named Railway, Airtable,
  Vercel, Supabase, Hostinger, Rakazo, Blotato, Docusign, Zapier, Remote
  Desktop Commander, Runpod, Graphify, WaveSpeed or VideoGen except a read;
  every systeme.io tool, reads included, until an exact read list replaces
  that (ruled 2026-12-04); GitHub Actions triggers; Drive trash; a curl or
  wget that writes to a non-local host; `gh workflow run`, `gh api` writes, `gh release`, `gh repo`,
  `gh secret`, `gh variable`, `gh run rerun`; and a force, delete or mirror
  push except `--force-with-lease` to a `claude/` branch. `GATED_SUFFIXES` and
  `READ_VERB` in the hook are authoritative, and moving a tool in or out of
  them is a commit and a ruling. Deliberately not gated: the daily `gh pr` and
  `gh issue` flow, Drive create and update, and GitHub pull request and comment
  calls. Since PR #498 (merged as d6cad32)
  Remote Desktop Commander `read_file`, `read_multiple_files` and
  `read_process_output` are gated, and videogen-docs `askDocs` and
  `keywordSearch` are reads.
- Ledger only: merges and `test_workflow`, under the standing approval. The
  daily reflection's own row passes with nobody present only when it is
  exactly that row, at most one per 12 hours (ruled by Tee 2026-10-22, "Exempt
  that one row" and "One per 12 hours"); the field level shape is in the hook
  and the detail file.
- A webhook turn, scheduled check-in, task notification, peer agent report and
  context summary are not human signals (`origin.kind == "human"`). A session
  with no human in it is refused on every gated call by design: hold the
  ruling for a card. An answered card is presence, not consent: reading the
  answer is your job.
- A subagent's gated call passes on the parent's signal and is refused once
  that signal ages out, so a workflow can outlive the window. Keep a workflow
  that makes gated calls short, or ask the card again before the part that
  needs the gate.
- It fails closed on a gated call when the transcript cannot be read, and no
  switch turns it off. It is not a sandbox: `npx vercel`, `railway up`, inline
  python or node and the GitHub MCP file tools are invisible to it.
- Bash command text with bidirectional controls or hidden variation selectors
  is refused even with a fresh signal; the hook names the codepoint and never
  rewrites. Use Edit or Write for literal text that needs them.
- The ledger is `.claude/ledger/gate-ledger.jsonl`, git ignored, in the
  container. `python3 scripts/ledger_receipt.py` renders it as a DEVON RECEIPT
  and posts nothing. Filing is the devon-thread-log skill or the
  `devon-capture` door, which needs the `x-devon-key` header. Measured
  2026-11-26: a network secret for that host existed in the cloud environment
  and the webhook still answered 403 twice. Which side is wrong is open. On a
  403, file the receipt through the Notion Thread Log and tell Tee.

The full gated list, the reflection row fields, the subagent measurements and
the unverified edges are in `docs/reference/GATE_LEDGER_DETAIL.md`, with the
UUID connector and Rakazo `send_message` matching, the WaveSpeed
`estimate_only` exception and the rule that an unwritable ledger does not
refuse a call.

## MCP servers in .mcp.json

`.mcp.json` and `enabledMcpjsonServers` in `.claude/settings.json` carry the
servers registered at project scope and must agree. Today both list
`blotato-help`, `videogen` and `videogen-docs`. The `graphify` entry is gone
(PR #498, merged as d6cad32): the claude.ai Graphify connector replaces it.
Every server on the lists must be one the gate names, so an unlisted write verb
on it is still gated; `test_gate_ledger.py` pins both. A server that wants a
sign in reads "needs authentication" in a cloud session until it is reached by
a claude.ai custom connector (OAuth, no key held anywhere; ruled by Tee for
VideoGen on 2026-11-26, on a card) or by an API key saved as a network secret.
Whether the MCP client's connection gets the proxy's injection is unverified
until it is tried.

VideoGen is where HardRule 6 in `services/devon/persona.py` (voice and
likeness owned, never rented; `test_devon_owned_voice.py`) meets a paid tool.
Nothing published under a show's name carries a stock voice or face. Its
narration, speech, dubbing, translate and narrator edits use a catalogue voice,
and any `actorEntityId` or `actorEntityIds` puts a rented face on the work
unless the entity is an ACTOR built from Tee's own reference images. Inside the
rule: an uploaded Tee clone track into `voiceover_to_video` with no
`actorEntityId`, or into `generate_avatar` on Tee's own ACTOR entity, with no
translate or narrator edit after it. Tee ruled on 2026-11-26, on a card, that
the avatar route is HeyGen's filmed twin and VideoGen's `generate_avatar` is
not scouted; the owned lane is the MuseTalk workflow `snRyzuQhPxkidipW`. The
per tool reading is in
`docs/devon/SYS_OPS_videogen-mcp-registered-and-gated_v1_2026-11-26-0123.md`.

## The Jev router

`.claude/hooks/jev_route.py`, wired on PreToolUse for Bash, Edit, Write,
NotebookEdit and every MCP tool, asks Jev, TypeSafe's typed decision model, two
yes/no questions about each call before it runs: would a dedicated tool do the
step better, and does it change something outside the repository or that cannot
be undone. It never prints allow, so it can only narrow what runs. Ruled by Tee
2026-10-16 over a recommendation to hold it, then rebuilt as an allowlist on his
2026-10-17 ruling "Hold it, rebuild as allowlist". It ships with `SEND = True`
(since 2026-10-29) and `ENFORCE = False` (shadow mode: it asks, records and
prints nothing). Flipping either is a ruling plus a one line commit, and
`test_jev_route.py` pins both. It fails open on every error, so a quiet hook
proves nothing; the evidence that Jev decided anything is the ledger
`.claude/ledger/jev-route.jsonl`. It reads no key from any environment variable:
the agent proxy adds the key for `api.typesafe.ai`. What leaves the machine is
an outline of tool names, flag names, paths and field names, never a value.
The reader model, outline rules and review rounds are in
`docs/reference/JEV_ROUTER.md`. Read it before editing the reader or the
outline: its tests run each reader case with the value installed and not
installed, and on a machine with no proxy the request leaves with no key and
gets 401.

## The receipt on a status doc

Every `docs/devon/SYS_OPS_*.md` carries a `## DEVON RECEIPT` block with nine
keys, `AREA`, `TYPE`, `ARTIFACT`, `DATE`, `DECISIONS`, `FINDINGS`, `OPEN`,
`STATUS` and `TOKEN` (the capture token line verbatim), and a `DATE` matching
the date in the filename (ruled 2026-09-09). The filename suffix is the UTC
hour and minute from `date -u +%Y-%m-%d-%H%M`, as in `_v1_2026-09-17-0342.md`:
derived, never chosen, because a picked letter raced (rulings 2026-09-15 and
2026-09-16). `test_devon_receipt_shape.py` enforces it, and its exemption list
of old docs may only shrink. `services/devon/receipts.py` is a different format
for the thread log; do not make one satisfy the other.

## Running a critic

Every arc closes with a fresh critic, and a critic earns its verdict by mutating
the real source, then reverting. Rules, each learned on 2026-09-09 (PR #177):

- **Spawn it with `isolation: "worktree"`.** The session's own tree is not
  scratch space: the stop hook reports the critic's changes, parent checks
  measure the critic's source, and a stopped critic leaves dirt with no owner.
- **The worktree may not start on your HEAD.** Check the commit out as the
  first instruction and have the agent echo it:

```
git fetch origin <branch> && git checkout -B verify <sha>
git rev-parse --short HEAD    # must match the sha you meant
```

- **Foreign changes in the tree:** do not commit or revert them blind. Ask
  `git diff --name-only <base>..HEAD` whether the path is yours.
- **The database is shared.** Every worktree uses one PostgreSQL cluster and
  `conftest.py` truncates `_DATA_TABLES` after every test, so two agents running
  the full suite collide (`duplicate key value violates unique constraint
  "users_email_key"`, a TRUNCATE waiting in `pg_stat_activity`). Give a
  concurrent run its own database; `test_live_state_ledger_provenance.py`
  hardcodes `meta_supreme_test` for the TEMP privilege check, so that one test
  must run against the real name.
- **Set `PYTHONPATH` to absolute worktree paths on every command.** The
  inherited value points at the main checkout, so a green run tests the wrong
  code.

## Workflow stages

Ruled by Tee 2026-10-16. Every workflow script splits its agents by what they
are allowed to touch, and each kind has its own agent type in `.claude/agents/`,
so the tier and the tool limits live in one file each instead of in every
script.

| stage | `agentType` | edits files | isolation |
|---|---|---|---|
| scan | `scanner` | never | none |
| edit | `editor` | yes, one fix | own worktree |
| verify | `verifier` | never in the main checkout | own worktree |

A `scanner` cannot reach a connector: its tools are Read, Grep and Glob. A read
of n8n, Drive, Railway or any other connector is the main session's or a
`general-purpose` agent's (found 2026-10-31, when 25 scanners returned 25
failed live reads).

- Pass `agentType` on every `agent()` call and leave `model` unset, so the
  definition decides the tier. Pass `isolation: 'worktree'` on every editor and
  verifier call too, and never let two agents run against the shared
  `meta_supreme_test`.
- The main session writes the script and reads only what survived
  verification. A workflow returns confirmed and unverified findings, each
  unverified one with its reason; refuted ones are dropped and counted.
- `worktree.baseRef` is `head`, and every editor still echoes
  `git rev-parse --short HEAD` first, because that echo is the proof.
- Editors run only checks that need no database. Anything that does runs one
  agent at a time in a plain loop, never inside `parallel()` or `pipeline()`.
- An editor commits its one fix on a branch named for its finding and returns
  the sha. The main session cherry-picks only fixes whose finding survived
  verification, one at a time, and a fresh verifier re-runs the failing check
  after each.

## Findings and fix loops

Ruled by Tee 2026-10-16.

**Every finding gets an independent verifier before it is reported.** A
finding is a claim that something is wrong: broken, missing, miscounted or out
of date. Before it reaches Tee, a chat reply, a PR or a status doc, a separate
agent checks it in a fresh context. It is handed the claim and the evidence
cited for it, never the finder's reasoning, and it is told to refute the claim
by re-running the check itself. A refuted finding is dropped. One the verifier
cannot settle is reported as unverified, with the reason. The finder rereading
its own work does not count, because a finder agrees with itself. A verifier's
verdict is not a new finding and needs no verifier of its own.

**A fix loop stops after two consecutive rounds with no progress.** A round is
one change plus one re-run of the check that failed. It made progress if the
measured failure shrank: fewer failing tests, fewer open findings, or the first
failure moving later in the run. After two rounds in a row without that, stop
guessing. Report what each round changed and what it measured, give the next
hypothesis, and put the decision to Tee on a card. On a pull request this
session owns, stopping still means one comment on the PR naming the failing
check and why it is not fixed yet, never silence. The cap of three revision
cycles in the `agent-output-gauntlet` skill (an account skill, not in this
repository) still holds beside this rule, and
whichever is reached first ends the loop.

## Skills in this repository

`.claude/skills/` carries twenty-seven. Twenty are ours: `steward` (CI and PR
conventions), `deploy-readback` (what production serves), `estate-reconcile`,
`devon-learning-lane`, `devon-grill`, `shadow-we-share-brand`,
`startup-reverse-engineering`, `paste-loop`, `tsws-repair-workflows`,
`tsws-shot-prompt`, `tqo-viral-output`, `nco-forge-viral-output`,
`acx-viral-output`, `genjutsu-open-workflow`, `watch-long`, `openmontage`,
`contentskills`, `mpt-shorts`, `bg-handoff` and `link-to-short`. Six of them, `openmontage`,
`mpt-shorts`, `genjutsu-open-workflow`, `contentskills`, `bg-handoff` and `link-to-short`, set `disable-model-invocation`
and run only when named. None of those is vendored. The descriptions and the
history of each are in the skill's own `SKILL.md` and in
`docs/reference/SKILLS_PROVENANCE.md`.

Seven are vendored: `scroll-craft`, `hypit`, `typesafe-ai`, `watch`,
`effectcraft`, `filmcraft` and `photocraft`. Never edit one in place: fixes go
upstream (for the ArtCraft three, to the source copy on Tee's VPS),
`test_vendored_skills.py` checks each against `MANIFEST.sha256`, and the skill's
`UPSTREAM.md` is read before syncing or running it. Do not also install a
plugin copy of a vendored skill. Three safety lines: `hypit` is Apache 2.0 plus
conditions, not MIT, and needs a commercial licence for hosted or sold use, and installing
`@hypit/hypit` or connecting paid providers is Tee's to approve;
never take the `watch` API key pasted in chat, because the gate ledger reads
every transcript; the EffectCraft and FilmCraft control channels carry no
authentication and the PhotoCraft one takes a token that never goes into chat.
Do not add `nateherk-design` to the pinned marketplace: it would load
`scroll-craft` twice.

The two numbers in the first sentence are pinned by
`test_estate_reconcile.py::test_the_skill_inventory_is_counted_from_the_directory`.

A pinned plugin is not a substitute here. `.claude/settings.json` enabling a
plugin does not install it, and in a Claude Code on the web session
`~/.claude/plugins/installed_plugins.json` reads empty while all three pinned
plugins show as enabled. `~/.claude/skills/` is no better: `$HOME` is in the
ephemeral container. Anything that has to load in a web session is committed
under `.claude/skills/`.

`.claude/settings.json` also pins three community plugins through the
`meta-supreme-pinned` marketplace in `.claude-plugin/marketplace.json`. Each
machine installs them once:

```bash
claude plugin install agentic-guardrails@meta-supreme-pinned
claude plugin install backend-security-skills@meta-supreme-pinned
claude plugin install test-generator@meta-supreme-pinned
```

Remove any `@claude-community` copy of the same name, which would otherwise
load beside the pinned one and win.
