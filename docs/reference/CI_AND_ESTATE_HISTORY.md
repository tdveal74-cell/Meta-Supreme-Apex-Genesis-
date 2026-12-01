# CI and estate history

This file was moved out of CLAUDE.md on 2026-12-01 so that CLAUDE.md stays small enough to load whole into every session.
CLAUDE.md holds the standing rule; the text below is kept verbatim as history and detail. Counts and path lists in it are as of the date each paragraph was written: read the job count, the workflow paths and the credential counts from the files and the estate, not from this page.

## Reproducing CI: job arrival stories, incident narratives and counts (from CLAUDE.md, as written)

CI is EIGHTEEN jobs, and on most pull requests you will see five. Five are in
`.github/workflows/ci.yml` (`standalone` then `container` and `engine` then
`api`, plus `dependency-audit` on every push). The sixth is
`.github/workflows/web-ci.yml`, path filtered to the web workspace, so a run of
Python-only PRs makes CI look like five. The seventh arrived on 2026-09-10:
`.github/workflows/audio-ci.yml`, filtered to the files that can change what
the speaker produces, so it appears only on a change to the audio path. It said
FIVE files until 2026-09-17, when the push to talk build added a second check to
the same job: `check:capture` drives the shipped capture worklet through the same
Chromium and measures the stream it hands over. Nine paths now, and the job runs
in both directions, the speaker and the microphone. It went in here rather than
into a ninth workflow because the whole cost of this job is the browser install,
and a separate one would pay it twice. Count the paths from the file.
`ruff check .` runs at the end of the api job, not as a job of its own.

The audio job exists because `check:audio` ran in no workflow at all and four
separate review passes found that. Its script's docstring said so deliberately:
it needs Playwright and a Chromium binary, neither pinned by this repository, so
it costs a browser download on every run that triggers it. Tee ruled on
2026-09-10 to wire it path filtered rather than into `web-ci.yml`. It installs
Playwright globally in the job instead of adding a devDependency, because a
lockfile change would put the cost inside web-ci's own path filter and make
every web pull request pay it. Both `loadPlaywright` and `findChromium` THROW
when missing, so a runner without Chromium turns the job red rather than green,
which is the direction that matters.

The eighth arrived on 2026-09-10: `.github/workflows/panel-smoke-ci.yml`,
filtered to the five control plane panels, the six routes they are served on
and the six API modules they read. It stands PostgreSQL, the FastAPI app and a
built Next server up inside the job, registers a throwaway account through the
real registration path, seeds one row per panel carrying a nonce, and drives all
six routes in real Chromium. It exists because `next build` prerenders those
routes and `tsc` compiles them while no `fetch` in any panel had ever executed,
and every honesty check under `apps/web/scripts` reads source text or an AST.
Same posture as the audio job: Playwright global rather than a devDependency,
and both resolvers THROW so a runner without Chromium turns it red. Do not point
`SMOKE_API_BASE` at a deployed surface: the run registers an account and writes
a project, a memory, a decision and a workflow.

The ninth arrived on 2026-09-11 in `df52510`, and this paragraph said eight
until 2026-09-15, when a readiness audit counted the `jobs:` keys of the five
files in `.github/workflows` instead of trusting the sentence: `render-worker-ci.yml`,
filtered to `deploy/render-worker/**`, runs on pull requests and on pushes to
`main`. Its own comment says what it proves, the argv and filter graphs the
builders emit and the HTTP contract against a listening server, and what it
does not, no pixel and no sample. The steward skill describes ci.yml's five
jobs and web-ci.yml's one, and since 2026-10-31 it sends the reader here for the
total. Before editing this number again, count it from the files.

The tenth arrived on 2026-09-17: `.github/workflows/pulse-watchdog.yml`, and it
is the first one that will NEVER appear on a pull request. It has no `push` and
no `pull_request` trigger at all, only `schedule` every three hours and
`workflow_dispatch`, so it runs on `main` and nowhere else. It reads the Build
13 beat log on the VPS over the n8n public API and exits non-zero when the
newest `pulse` row is older than the Pulse's own `MISSED_BEAT_H`. It exists
because `missed_beat` is computed BY the Pulse, so the Pulse can report a late
beat and never a stopped one, and every organ that could watch it lives on the
same instance and dies with it. The alarm channel is the job going red and
GitHub mailing the owner; there is deliberately no SMTP in it. It needs one
repository secret, `N8N_VPS_KEY`, and until that exists every run goes red with
exit 2 saying so, which is the intended direction: a watchdog that skipped
quietly when unconfigured would report green while watching nothing. Its
decision logic is unit tested in `test_pulse_watchdog.py` in the standalone job;
those tests prove the verdict function and prove nothing about the key or the
host, and the file says so.

**It shipped reading one signal and that signal lied for thirty six hours.**
Found 2026-09-22. `Record Beat` sits on a branch parallel to the email branch,
both fed by `Compose Pulse`, so the beat row lands about 150ms into a run that
then takes twelve seconds to die. The Heartbeat failed TEN consecutive runs
from 2026-09-20T16:00 to 2026-09-22T22:00, seven of them by the time this
paragraph was first written, every one killed at `Send Pulse` by `Invalid login:
535-5.7.8`, and the watchdog printed `OK: the Pulse last beat at
2026-09-21T22:00:15.119000Z, 5.6h ago` from the row an errored run had written.
The script now also reads errored executions of the Heartbeat itself and alarms
on one inside the same window. The lesson generalises past this file: a monitor
that reads an artifact produced BEFORE the failure it looks for will keep
reading a healthy artifact off a dead organ. That is the third instance in one
arc, after the `neverError` provider nodes and `saveDataSuccessExecution: none`.

**SIXTEEN workflows send on one credential, across TWENTY `emailSend` nodes,
and this paragraph said FOUR and then AT LEAST SIX before anyone counted.** SMTP
credential `AgSGuaA2pnZsrZcJ` carries every alerting node in the estate. Not one
`emailSend` anywhere sits on a different credential, so one dead password takes
the whole channel. The Gmail OAuth credential it replaced died the same way on
2026-09-01.

Counted on 2026-09-22 by reading all 45 active workflows and the credential id
on every node, not by opening the ones a session could name. The workflows:
Heartbeat, `DEVON - Error Alarm`, `DEVON Pipeline Watchdog`, `OS - Error Handler
(all pipelines)`, `DEVON Capture Nudge`, `DEVON Precedence Guard`, `DEVON -
Monthly Credential Review`, `DEVON - _To Delete Auto-Purge`, `DEVON - Weekly
Table Backup`, `DEVON - Ledger Janitor`, `DEVON Approval Queue`, `DEVON Soul
Layer Write-Back`, `DEVON - Build 12 Ledger Feeder` (two nodes), `DEVON - Driver
Poll`, `DEVON - Soul Committer` (three nodes), `OS 29 - Platform Policy Sensor`
(two nodes).

Two of those change what the outage costs. `OS 29 - Platform Policy Sensor` is
the compliance lane, scanning platform policy pages daily, and email is its only
channel. `DEVON - Weekly Table Backup` has no sink but email either: it builds
four CSVs and discards them, so there is no backup at all while the send is
dead.

The two earlier numbers are the lesson. FOUR came from the workflows a session
chose to open on name and was written up as "counted from the workflow list",
which was false. AT LEAST SIX came from adding two the error list happened to
surface, which is still reading the lane rather than the estate, and it was
written as a floor precisely because nobody had run the enumeration. Running it
took reading 45 workflows. Do not raise or lower this number by reading another
execution; re-run the enumeration.

`OS - Error Handler` set `onError: continueRegularOutput` until 2026-09-22, so
the error handler every pipeline names reported SUCCESS while no fault email
went anywhere. Tee ruled it loud that day and executions 766 and 769 now read
`status: error` where the same lane read `status: success` before. The two
GitHub Actions watchdogs still work, and only because they deliberately carry no
SMTP.

**That credential is live again as of 2026-09-22T22:25:33Z, and the proof is not
the settings dialog.** Tee repaired `AgSGuaA2pnZsrZcJ` in place rather than
making a new one, and it is still the only credential of type `smtp` on the
instance, so all twenty nodes came back on the one fix. Proving it took reading
the lane's own receipt, because a green execution does not separate a send from
a skipped send: `Only If Email` returns `[]` on a quiet beat, so execution 601
on 2026-09-20 read `success` in 0.165s having sent nothing at all. The receipt
is `devon_heartbeat_log` row 122, `beat_at 2026-09-22T22:25:32.599Z`, where
`emailed` flipped to `yes` at 22:25:33.426Z, and `Mark Emailed` runs only off
the success output of `Send Pulse`. Row 121, the 22:00:15Z beat twenty five
minutes earlier, still reads `no` on the same workflow, unedited since
2026-09-17T12:30Z, with the same credential id on the node. To prove a mail
credential here, run the Heartbeat and read that column. Do not report a
credential panel's test button as a result.

**Testing a rate limited alert lane by hand SPENDS the window you meant to watch
it in, and that manual run is not proof the schedule works.** Ruled worth filing
by Tee 2026-09-23. The manual run at 22:25:32Z proved the send and, in the same
stroke, set `lastEmailed` to its own timestamp. `EMAIL_EVERY_H` is 22, so the
scheduled beats at 04:00, 10:00 and 16:00 were 5.6h, 11.6h and 17.6h past it and
NONE of them should send. Execution 819 fired unattended at 2026-09-23T04:00:15Z
and returned success in 0.213s with row 124 reading `emailed: no`, which is the
lane working correctly and proving nothing about the send. THE HEARTBEAT'S OWN
first unattended send was therefore pushed to its 22:00:15Z beat, 23.6h out.

**That sentence said "the first unattended send" until 11:18Z the same day, and
it was a lane fact written as an estate fact, in the commit that follows "count
from the estate, not from the lane."** Reading the mailbox rather than the one
workflow: estate mail resumed at 2026-09-22T23:35:54Z, seventy minutes after the
repair, and SEVEN messages were delivered before the Heartbeat's window even
opened. `DEVON Precedence Guard` execution 855 is the confirmed scheduled one,
`mode: trigger` at 2026-09-23T11:00:55Z, delivered and carrying a real result.
The rate limit rule above is still true of the lane it was written about, and
the estate was never waiting on it. When a claim is about the whole channel,
read the whole channel: the mailbox is one search.

This estate is mostly rate limited alert lanes, so the shape recurs:
Heartbeat on `EMAIL_EVERY_H`, and every finding keyed so a persisting condition
alerts once and then rides the daily pulse. Before hand firing one, work out
what its own clock will do afterwards, and expect to wait a full period for the
unattended proof. What a manual run does prove is the credential and the send
path; what only a scheduled run proves is the schedule.

**GOOGLE DRIVE IS ALIVE TOO, measured 2026-09-23T11:00:55Z, so everything below
about it being dead is history rather than state.** It could not
be settled from an execution list: `DEVON Precedence Guard` swallows its Drive
failure and dies at the send, so its `status: error` could not separate a dead
credential from a live one, and `DEVON - _To Delete Auto-Purge` retains exactly
one execution, the 2026-09-20T14:00:56Z clean read that bracketed the death.
With mail alive the Guard's own verdict finally arrived: execution 855,
`mode: trigger`, success in 3.136s against 0.52s and 0.98s on the two dead days,
and the email reads `Scanned 188 files in _Devon Core` with real file ids and
created timestamps. A swallowed failure cannot produce that, so `NW3vR6nNcMoUkJyJ`
is live and the EIGHTEEN Drive nodes across SIX workflows below are back.

Two open items came with it, and they are Tee's rather than defects: one
byte-identical duplicate pair in `_Devon Core`, both named
`SYS_LOG_ruling-build01-closure_2026-08-23.md`, and one unversioned canon file,
`CONTEXT-PILL_2026-09-22-2220.md`.

**A second credential is also dead, and TWO of the lanes it feeds write a
false record rather than failing.** Google Drive OAuth credential
`NW3vR6nNcMoUkJyJ`, dead between 2026-09-20T14:00:57Z and 2026-09-21T11:00:55Z,
bracketed by the Auto-Purge's last clean read. Found because `DEVON Precedence
Guard` composes its own honest alarm, "Could not read _Devon Core, so duplicates
could not be checked. The credential \"Google Drive account\" needs to be
reconnected. This is NOT a clean result", and then dies at the send on the SMTP
credential. One dead credential hid another.

Counted from the estate on 2026-09-22, all 45 active workflows, credential id on
every node: EIGHTEEN Drive nodes across SIX workflows. The count matters less
than the split by error handling.

| workflow | nodes | on failure |
|---|---|---|
| `TQO FINAL V5` | 9 | 3 throw, 6 swallow |
| `DEVON - Drive Draft Writer` | 3 | swallow, then refuse with a named reason |
| `DEVON - iPhone Inbox Capture` | 2 | both throw |
| `DEVON - _To Delete Auto-Purge` | 2 | the read throws, so nothing is purged |
| `DEVON Precedence Guard` | 1 | swallows, composes the BLIND alarm above |
| `DEVON - Duplicate Sweep` | 1 | swallows, then writes a false record |

A node that throws is safe here: the run dies and nothing is claimed. The two
that are worse than being down are the ones that swallow and then write.

`DEVON - Duplicate Sweep`: `Move to _To Delete` swallows, and `Mark Superseded`
then wrote into Airtable a Notes string composed BEFORE the move was attempted,
"Moved to _To Delete on <date>", and set `Triaged: true` whatever came back.

`TQO FINAL V5`: `Repurpose: Drop Caption File` and `Repurpose: Drop Video` both
swallow, and `Repurpose: Mark Handed Off` then PATCHed the slot to `Status:
Ready` with a `Posted At` stamp and a note saying the file was dropped in the
Repurpose folder and "if nothing appears, the workflow on their side is not
pointed at this folder". It blamed a downstream lane for a file this one never
wrote.

**BLAST RADIUS ZERO, AND THE FIRST WRITE-UP OF THIS SAID OTHERWISE.** That
version read "every duplicate it touched since the credential died is recorded
as filed and closed", which was taken from the code and never from the data.
Measured 2026-09-22: `Inbox Captures` (tbl4ziFRbl5mnUcKc) holds 13 rows, all
read; none carries a "Moved to _To Delete" note, none is Triaged, and exactly
one has a `Filename` at all, so no duplicate pair can form. `Publishing Slots`
(tblQgQ3JdpoKOANXh) holds zero rows. Neither lane has ever written a false
record. The defect is real and would have landed on the first matching row; it
had not landed. Grade the blast radius from the store, not from the branch that
would have taken it.

Both were repaired the same day on Tee's ruling, fix the code and leave the
records. A `Confirm Move` node and a `Confirm Drop` node read the Drive file id
back and compose the note honestly in both directions, and on a failure the
repurpose PATCH carries the Notes field ONLY, leaving `Status` and `Posted At`
untouched rather than inventing a new option under `typecast`. Nineteen fixture
cases, both bodies, success and dead credential and 200-with-no-id and an empty
error object.

The two lanes recover differently, which is worth knowing before trusting
either. `Find Duplicates` reads every capture row with no `Triaged` filter, so
the sweep re-detects the same duplicate and rewrites its own note on the next
run. `Repurpose: Due Slots` selects on `{Status}='Pending'`, so a slot flipped
to `Ready` is never selected again and would have been stranded permanently.

Graded honestly: those nine TQO nodes have NOT fired since the credential died.
Every `TQO FINAL V5` failure from 2026-09-19 on is the Cerebras 402, execution
614 read back to confirm, and the successful runs exit in under a second having
found no work. The provider outage stopped the pipeline upstream of every Drive
node. That damage is armed, not done, and it lands the day a model provider
answers again.

The whole TSWS block, all six workflows, carries no Drive credential at all. It
works through the render worker on the VPS filesystem.

Second order: the Action Router's allowlist routes `drive.draft` to the Drive
Draft Writer, and the Face's system prompt names that executor as the one chosen
when a job "reads like a draft, outline, script, memo, brief or checklist". It
refuses cleanly, but `saveDataSuccessExecution: none` means the refusals leave
no execution to read.

The eleventh arrived on 2026-09-17 alongside the tenth, and for the same reason
one layer down: `.github/workflows/provider-watchdog.yml`, `schedule` only, every
three hours at :30. It reads the instance's errored executions and goes red when
a model provider is refusing calls. It exists because the content pipeline has
now been stopped twice by exactly that and neither time did anything report it.
On 2026-08-14 the teardown found both script writers dead on Anthropic's "Your
credit balance is too low". On 2026-09-17 Cerebras answered HTTP 402 to eight
scheduled runs between 01:00Z and 19:00Z, with seventeen nodes of `TQO FINAL V5`
routed through it, and it was found by a session that had come to look at
something else.

The ruling asked for a balance alarm. Anthropic publishes no balance endpoint
and neither does Cerebras, so that was only a third buildable and the script
says so in its own docstring rather than implying otherwise. It watches refusals
instead, which every vendor emits: 402 and 401 alarm because they never clear
themselves, 429 is counted and reported because it usually does. It shares
`N8N_VPS_KEY` with the Pulse watchdog and fails the same way when the secret is
absent.

**Do not pause a content trigger to quieten a provider outage.** This watchdog
reads FAILURES, so a paused workflow produces none and it would report OK over a
pipeline just as dead. The noise is the signal. That trap is written into the
workflow file too, because it is the obvious next thing a tired operator would
reach for.

**A lane that swallows its provider's refusal is invisible to an error list.**
Found hours after that script shipped, by reading the live nodes for a different
question. `TQO FINAL V5` throws on a refusal and lands in the error list. `DEVON
Face` and `DEVON Drive Draft Writer` do not: both set `neverError` and
`onError: continueRegularOutput` on their Cerebras node, on purpose, so a 402
there produces a SUCCESSFUL execution and Face answers "I could not reach my
language lane, ask again in a minute", which reads the same on day one and day
eight. The watchdog now reads the newest successful runs of every lane that
calls a provider host and swallows the answer, derived from the workflows rather
than listed, so a third lane written that way is covered the day it lands.

**FOUR lanes cannot be covered, and this paragraph said ONE until the watchdog
itself corrected it.** A lane that sets `saveDataSuccessExecution: none` leaves
nothing for any execution reader to open on a successful run, so a swallowed
refusal there is invisible. The first live run, 2026-09-18T01:06:58Z, named
them: `DEVON Drive Draft Writer`, `DEVON Intake Former`, `DEVON Intelligence
Router` and `DEVON iPhone Inbox Capture`. The count was written from the two
workflows a session happened to read rather than from the estate, which is the
same miss the first law tabulates, committed in the commit that shipped the fix
for it. The script derives the list precisely so nobody has to count; do not
edit that number by hand, read it out of a run.

The refusal is not lost in any of them, it is just not in an execution: the
draft writer returns `refused` on the envelope and the state ledger holds it,
and `iPhone Inbox Capture` falls back to keyword tagging and writes "Cerebras
unavailable (HTTP 402), fell back to keyword matching" into the Airtable row's
Notes. That last one matters more than it reads: every phone capture during a
provider outage is tagged by keyword instead of by the model, and the only
evidence is a sentence in a field nobody opens. Reporting coverage that does not
exist is the failure the script exists to prevent, so it discloses the gap in
both the OK line and the ALARM line.

Graded honestly, because over-calling a finding is its own error: the first
version DID catch the 2026-09-17 outage and the test replaying it passes
unchanged. The gap is an outage confined to the soft failing lanes, which is
what a provider split or a paused content trigger would produce.

**A new schedule only workflow does not fire at its first slots, and that is
not a defect.** Measured twice, which is the only reason it is written as a
rule rather than a guess:

| workflow | registered | first `event: schedule` run | delay |
|---|---|---|---|
| `pulse-watchdog.yml` | 2026-09-17T11:14:49Z | 16:21:01Z | 5h06m |
| `provider-watchdog.yml` | 2026-09-17T22:56:31Z | 2026-09-18T04:59:54Z | 6h03m |

The provider watchdog passed its 00:30Z and 03:30Z slots unfired and then ran
at 04:59:54Z, an hour and a half after the slot it belongs to. Lateness does not
stop after the first run either: the Pulse's scheduled runs have landed at
16:21:01Z, 20:59:10Z, 23:29:55Z and 03:26:54Z against a `0 */3` cron, so twenty
to ninety minutes late is ordinary and a skipped slot has been seen. Wait about
six hours and two slots before calling a new scheduled workflow broken, and use
`workflow_dispatch` to prove the script itself in the meantime, which is how
both of these were proven.

This corrects the reasoning in `PR #272`, not its conclusion. That merge said a
missed slot is platform behaviour and cited the gaps between consecutive Pulse
runs. The gap argument was the weak half: gaps say nothing about a workflow that
has never fired. The first run delay is the half that carries it, and it was
available and unused at the time.

**The alarm going red every three hours during an outage is the design, not a
new fault.** The channel is the job failing and GitHub mailing the owner, so a
provider refusal that lasts a week produces a red job and an email every three
hours for a week. Silence is the failure mode this replaced.

The twelfth arrived on 2026-10-06: `.github/workflows/registry-check.yml`,
`schedule` only, once a day at 07:41Z, plus `workflow_dispatch`. It runs
`scripts/show_registry_seed.py --check` against the two n8n data tables the
show registry module seeds, `show_registry` and `show_series`, and goes red on
drift, on a stranger row or on a missing `N8N_VPS_KEY`. It never seeds: settling
drift is a ruling. Tee ruled it daily on a card the same day, because a check
on merge alone would miss a hand edit made in the n8n editor. Counted from the
`jobs:` keys of the eight files in `.github/workflows`, not from this paragraph.

The thirteenth arrived on 2026-10-07: `.github/workflows/carousel-render.yml`,
`schedule` only, once a day at 12:13Z, plus `workflow_dispatch`. Tee ruled one
carousel per episode, automatic, from our own HTML templates, for review only.
It reads both content tables, draws every packaged carousel in Chromium with
`tools/carousel/render.mjs`, and uploads the slides as the run's artifact. It
never posts and never writes to the instance, and it goes red on a missing
`N8N_VPS_KEY` like the other scheduled jobs. Counted from the `jobs:` keys of
the nine files in `.github/workflows`, not from this paragraph.

The fourteenth and fifteenth arrived without moving this count. It said
THIRTEEN while the files held fourteen from 2026-10-21 and fifteen from
2026-10-22, found on 2026-10-31 when the sixteenth was added and the `jobs:`
keys were counted. The fourteenth is
`.github/workflows/quality90-ai-review.yml`, committed to main as `067d32d` on
2026-10-21: pull requests only, filtered to `services/quality90_ai/**`,
`n8n/quality90-ai/**` and itself, so it never runs on main. Its one job,
`offline`, runs the reviewer's byte and source binding tests, the n8n signature
tests and a compile check, and its step names say no model call and no write.
The fifteenth is `.github/workflows/browser-worker-ci.yml`, merged in PR #400
on 2026-10-22: pull requests and pushes to main, filtered to
`deploy/browser-worker/**`, `app/services/devon_browser.py`,
`app/services/agent_tasks.py`, `test_devon_browser.py` and itself. It runs
`deploy/browser-worker/validate.sh`, and its header says a missing Chromium, an
unsupported sandbox or any skipped test is red, and that it activates no worker.

So the number is pinned now:
`test_estate_reconcile.py::test_the_ci_job_count_is_counted_from_the_workflows`
sums the `jobs:` keys of every file in `.github/workflows` against the number
in the first sentence of this section, and fails when a workflow file is named
nowhere in this section. A new workflow moves this prose in the same commit or
the api job goes red.

The sixteenth arrived on 2026-10-31: `.github/workflows/dependency-audit-daily.yml`,
`schedule` once a day at 05:23Z plus `workflow_dispatch`. It runs ci.yml's
`dependency-audit` job exactly, and
`test_estate_reconcile.py::test_the_daily_audit_runs_what_the_ci_audit_runs`
fails when the two jobs differ in anything but their names, so change both
together. It exists because on
2026-10-30 four advisories against `pyasn1` 0.6.4 turned the audit red on PR
#441, which touched no requirements file. Main's last run, the day before, had
been green and the advisories were newer than it, so the vulnerable pin sat in
the closure Railway builds with nothing reading it until somebody pushed. Tee
ruled it on a card on 2026-10-31, "Add it". It reads only and uses no secret.
The critic of this workflow found that the audits masked each other: one red
`pip_audit` call stopped the soul host's audit and `pnpm audit` from running, so
an advisory left open hid any newer one behind it. Each audit now runs after an
earlier one goes red, and `pip_audit` runs with `--strict`, so a dependency it
could not check fails the audit. Without the flag it prints a skip and exits 0.
Both changes are in ci.yml's job as well. A red run is most often a new advisory, but
a registry or advisory service that did not answer turns it red too, so read the
log before bumping a pin. An advisory left open turns it red every day until it
is fixed.

The seventeenth arrived on 2026-10-31: `.github/workflows/presence-image-ci.yml`,
pull requests and pushes to `main`, path filtered to `apps/presence/**`,
`services/**`, `requirements.txt`, `infrastructure/docker/Dockerfile.presence` and
itself. It builds the presence image, imports the app inside it, starts it and
reads `GET /health`. It exists because, read on 2026-10-31, every live Railway
deployment had been built with Railpack on Python 3.13 while CI built the
Dockerfiles on 3.12,
so the job named "Railway container contract" tested an image Railway never
built, found while scoping Tee's ruling of that morning to build the presence
image in CI and confirmed by two independent verifiers. Tee ruled on a card to
point Railway at the Dockerfiles, which makes this job and the container job
build what deploys for each service that has been switched, and for none that
has not. Scouting for the switch found the API reads
`policies/reliability/profiles.v1.json` per request and `Dockerfile.api` did not
copy it; it does now, and the container job checks the file is in the image.
Whether a service is switched is a Railway setting and this file cannot show it:
read `build.builder` from `get-service-config`, and a build log for its `FROM`
line, before saying what production runs. A builder changed back in the
dashboard reopens the gap and nothing here would notice.

The eighteenth arrived on 2026-10-31: `.github/workflows/automation-registry-check.yml`,
`schedule` once a day at 08:17Z, plus `workflow_dispatch` and pushes to main
that change the registry, checker or workflow itself. Tee ruled it on
a card the same day, "Build the registry", after Nate Herk's agent management
framework was read against the estate and the one gap was no record of who owns
each automation or when a person last read it. It runs
`scripts/automation_registry.py --check` against `registry/automations.json`,
one row per active workflow with an owner, a lane and a review date, seeded from
the instance's own listing: 116 workflows, 68 active, read 2026-10-31. The 45
in the credential paragraphs above is the 2026-09-22 count. It goes red on an
active workflow with no row, on a row whose workflow is gone or inactive, and on
a recorded review older than 90 days or older than the workflow's last change.
Rows with no review date are counted on every run and do not alarm, because the
seed recorded none and inventing dates would be a false record. It reads only and
goes red on a missing `N8N_VPS_KEY` like the other scheduled jobs. Its first
run, by hand on 2026-11-01 after the merge, read 254 workflows from the public
API against the connector's 116, both with 68 active, and returned OK; why the
two totals differ was not settled.

From 2026-11-01 it also claims the automations that run from this repository,
ruled by Tee on a card the day before, "Add them in a second PR": every file in
`.github/workflows` and every hook script `.claude/settings.json` wires in
through `$CLAUDE_PROJECT_DIR`, 14 and 3, derived from the files rather than
listed. `test_automation_registry.py` checks that coverage offline in the
standalone job, so a pull request that adds a workflow file or a hook nobody
has claimed in `registry/automations.json` goes red. A repository row's review
is measured against the last commit that touched its file, so the daily job
checks out full history and the script refuses a shallow clone, which would
date every file to the one commit fetched. The checkout in a cloud session is
shallow too: `git fetch --unshallow origin` before running `--check` there.

**The standalone list above drifted and was regenerated from `ci.yml`.** It
named 30 files while the job ran 36, missing `test_devon_data_tables.py`,
`test_devon_table_id_conversion.py`, `test_devon_provider_billing.py`,
`test_devon_spoken_input.py`, `test_presence_hearing.py` and
`test_presence_livekit_publisher.py`, so a local run reported 114 fewer tests
than CI and a commit message carried the wrong count. Regenerate it from the
job rather than editing it by hand.

The standalone job runs with no database. This paragraph said it also runs
with **no** `PYTHONPATH` until 2026-09-09, when a worktree agent read the file
and found otherwise: `ci.yml` sets `PYTHONPATH` in its top level `env:` block
(line 14), which applies to every job, and `standalone` declares no override.
Reproducing it with the variable unset is therefore **stricter than CI, not
equal to it**, which is why the commands below are still the ones to run: they
catch an import CI would let through. Keep the list of files in step with the
job, which is the real thing the local run mirrors.

## Reproducing CI: running the standalone job beside the full suite (from CLAUDE.md, as written)

**Do not run the standalone job while the full suite is running.** Found on
2026-09-17. The full api suite was running in the background when the standalone
list was run in the same container, and
`test_presence_service.py::test_interrupt_for_another_turn_acks_without_cancelling`
failed with `assert 'frame' == 'state'`: the socket delivered an audio frame
where the test expected the state change, which is an ordering assertion losing
to CPU contention. The job took 14.21s under load and 7.28s alone, and it
returned `992 passed` alone, on `origin/main` in a clean worktree, and on the
branch. This is the CPU sibling of the database collision documented under
"Running a critic": neither is a defect in the branch, and both cost a
diagnostic detour if the concurrency is not noticed. Run one suite at a time,
and re-run alone before believing a timing failure.
