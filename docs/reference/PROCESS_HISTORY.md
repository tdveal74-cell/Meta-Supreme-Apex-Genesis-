# Process history behind the standing rules

This file was moved out of CLAUDE.md on 2026-12-01 so that CLAUDE.md stays small enough to load whole into every session.
CLAUDE.md holds the standing rule; the text below is kept verbatim as history and detail.

## The first law: two long bullets (from CLAUDE.md, as written)

- **An n8n edit is a DRAFT until it is published, and the tool says success
  either way.** Found 2026-09-22 on `OS - Error Handler (all pipelines)`.
  `update_workflow` returned `appliedOperations: 2` while the running workflow
  was untouched: `versionId` held the new draft and `activeVersionId` still held
  the old live version. Reporting that as fixed would have been a false claim
  about production with a successful tool call behind it. Call
  `publish_workflow`, then read the workflow back and check `activeVersionId`
  equals `versionId` and `activeVersion.sameAsDraft` is true. The status docs
  have done this read back since 2026-09-15; it belongs here because this file
  is what a session reads first.
- **A green watchdog run means no refusal inside its window, never that the
  outage is over.** Claimed 2026-09-22, from three consecutive green provider
  watchdog runs at 20:05Z, 00:13Z and 05:15Z. It cost one execution read to
  disprove: `TQO FINAL V5` execution 679 took HTTP 402 from Cerebras at
  2026-09-21T10:20:00Z. The watchdog was right and the reading was wrong.
  `WINDOW_H` is 6.0 and the lane that calls Cerebras fires once a day on
  `Daily 6am - Script Writer`, 10:20Z, so roughly eighteen hours out of every
  twenty four are green whether or not the provider is refusing. It did alarm,
  three times, runs 13 and 14 on 2026-09-20 and run 18 on 2026-09-21, the last
  reading `ALARM: ... Failing node(s): Write Script (Cerebras)`. Before reading
  a green watchdog as recovery, check how often the lane it watches actually
  calls the provider. Where the cadence is longer than the window, green is the
  expected answer and carries no information.

## Ship discipline

Small PRs on the designated branch, draft first, full local validation before
every push. Merge only with Tee's explicit authorization, which has been
standing since 2026-10-11; the ruling is below. After a designated
branch's PR merges, restart the branch from `origin/main` under the same name.
Close an arc with a dated `docs/devon/SYS_OPS_*` status doc and a DEVON thread
log receipt.

A handover's "CI green" is a claim, not a fact. Check the Actions history for
the claimed head SHA before building on it. A green Vercel preview is not
production; load the `deploy-readback` skill before saying any surface is live.

**Tee's word in the session is the review of record.** Ruled 2026-09-09, after
a close-out doc recorded the GitHub timeline carrying no `reviewed` event on
PR #176 and six seconds between leaving draft and merging. GitHub review is not
the gate here and a missing `reviewed` event is not a finding; do not wait on
one, and do not write it up as a gap. His explicit authorization is still
required to merge, and it arrives in chat.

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
choice." It followed a run of reports that ended with the decisions written as
prose lists, "Your rulings: either exempt this one table write from the gate,
or stand the routine down" and "Three things waiting on you", which is the
2026-09-16 failure in a shorter form. A ruling is never a sentence in a report.
It is a multiple choice question on an `AskUserQuestion` card, two to four
options, the recommended one first, each option's cost in its own description.
A scheduled or webhook wake has nobody to answer a card and is often barred
from messaging him at all, so it holds the decision and asks it on a card the
next time he is present; it does not write the choice into its closing line.
An instruction for him to carry out, such as a test only his phone can run, is
not a ruling and can stay in prose.

**Merge approval is standing.** Ruled by Tee 2026-10-11, in chat, after a
session asked him to merge PR #325, a records-only correction, on a card: "You
have my approval to merge at all times." So a session no longer asks for a
merge. It merges a PR it opened on its designated branch once every check on
the PR's head commit has passed, there is no merge conflict, and no review
thread is waiting on it, using a merge commit titled `Merge PR #N: <title>`,
which is the form the steward skill already names for a standing grant. The
two paragraphs above that say his authorization arrives in chat stay true: it
arrived, once, and it stands until he withdraws it.

A Vercel preview status is not one of those checks. Ruled by Tee 2026-11-01 on
a card, "Merge; Vercel never gates", after PR #469 passed every CI job while both
Vercel previews read failed on the account's free limit of 100 deployments a
day, a PR that touched no web or soul file. The `steward` skill already said
this; this sentence said "every check" and the two disagreed. The checks that
gate a standing merge are the GitHub Actions jobs on the head commit. A red
Vercel preview is still read and named on the PR, and a green one still proves
nothing about production: the deploy read-back after the merge applies either
way. PR #468 had merged the night before on the same footing, before the rule
was written down.

The grant covers the merge and nothing before or after it. Full local
validation before every push, a fresh critic before an arc closes, and the
deploy read-back after a merge all still apply, and a red check is never
merged past on a guess that it is a flake. It covers nothing else that is his
to decide either: publishing an n8n workflow, setting a variable or a secret,
and every other ruling still go to him on a card.

## The receipt on a status doc

Ruled 2026-09-09. Every `docs/devon/SYS_OPS_*.md` carries a `## DEVON RECEIPT`
block with nine keys, `AREA`, `TYPE`, `ARTIFACT`, `DATE`, `DECISIONS`,
`FINDINGS`, `OPEN`, `STATUS` and `TOKEN`, the capture token line verbatim, and
a `DATE` matching the date in the filename. Extra keys are welcome; those nine
are the floor. `test_devon_receipt_shape.py` enforces it, so do not describe
the rule in prose and hope.

Ruled 2026-09-15: from 2026-09-16 every status doc's filename carries a
sequence letter after the date, `_v1_2026-09-16a.md`, then `b`, `c` within the
same day and unique across that day, because the readiness audit found six
same day pairs that supersede each other in an order the filenames could not
express. The same test enforces it; docs dated on or before 2026-09-15 keep
their names.

Ruled 2026-09-16, on the first full day that letter existed, because it
collided that same day. Two sessions forty three minutes apart each wrote a
2026-09-16 doc and each picked `a`. Neither was careless: an unmerged branch is
invisible from another container, so both read an empty day and both took the
first free letter, and PR #235 merging second turned `main` red. A picked
suffix races whenever two sessions write on the same day.

So from 2026-09-17 the suffix is the UTC hour and minute the doc was written,
`_v1_2026-09-17-0342.md`. Get it from `date -u +%Y-%m-%d-%H%M` rather than by
reading the directory; the point is that it is derived, not chosen, so two
sessions reach different answers without seeing each other. A collision now
takes two docs written in the same minute, and the same test still catches it.
2026-09-16 itself stays letters only: its docs are already named, and digits
sort before letters, so allowing both forms on one day would misorder the only
thing the suffix exists to order.

Enforcement is an exemption list of exact filenames, not a date cutoff, because
a new doc can carry an old date in its name and a filename cannot be forged
that way. The list is the migration backlog and it may only shrink: one test
fails if it names a doc that no longer exists, another fails if a listed doc
already satisfies the canon and is still listed. Forty five docs were exempt
when the rule landed, most of them August handovers that may not be status docs
at all, which is a call for Tee rather than forty guesses.

`services/devon/receipts.py` is a different format for a different job, the
thread log capture path. It reads a `=== DEVON RECEIPT v1 ===` block and
`detect_format` returns None for every status doc. Do not try to make one
satisfy the other.

## Running a critic

Every arc here closes with a fresh critic, and a critic earns its verdict by
mutating the real source: registering a tool that should not exist, deleting a
guard, feeding an input nothing else feeds it, then reverting. That is the
method working rather than a critic misbehaving.

**Spawn it with `isolation: "worktree"`.** A critic, or any subagent told to
mutate the source, gets its own checkout. The session's own tree is not scratch
space, and a critic that shares it costs three ways. All three happened in one
session, 2026-09-09, PR #177:

- The stop hook reported uncommitted changes that were the critic's.
  `app/api/v1/router.py`, a new `app/api/v1/agent_skills.py` and
  `app/api/v1/agent_tasks.py` each appeared and reverted inside three commands.
  Committing them would have pushed a throwaway probe as if it were the work.
- Any check the parent runs while a critic holds a mutation is measuring the
  critic's source, not the branch's. A green run in that window proves nothing
  and has to be thrown away and repeated.
- A critic that stops mid mutation leaves dirt with no owner, and the next
  session cannot tell it from real work.

If foreign changes do turn up in the tree, do not commit them and do not
revert them blind. Ask whether the path is in your own diff first, with
`git diff --name-only <base>..HEAD`, and leave alone anything that is not.
A path you did not touch belongs to something still running.

**The worktree does not start on your HEAD.** Measured on 2026-09-09: the
parent sat on `b8fd28b` and the new worktree came up on `2b09dbd`, which is
`origin/main`, so `test_devon_hermes_surface.py` did not exist in the critic's
checkout at all. A critic handed the wrong commit reviews code the branch does
not have and reports green, which is the most expensive answer it can give.
Check the commit out yourself as the first instruction in the prompt, and make
the agent echo `git rev-parse --short HEAD` back in its report so a wrong base
shows up in the receipt rather than in the verdict:

```
git fetch origin <branch> && git checkout -B verify <sha>
git rev-parse --short HEAD    # must match the sha you meant
```

Two things that are already handled, so nobody re-derives them:
`.claude/worktrees/` is in `.gitignore`, and the worktree is removed on its own
when the agent leaves it unchanged.

**The isolation is of the filesystem only, and the database bites.** Every
worktree shares this container's one PostgreSQL cluster, so two agents running
the full suite are writing the same `meta_supreme_test`, and `conftest.py`
truncates one global `_DATA_TABLES` list after every test. Measured on
2026-09-09, when this was written as a caution and then promptly happened: a
worktree agent's suite returned `8 failed, 1493 passed, 56 errors`, the errors
reading `duplicate key value violates unique constraint "users_email_key"`,
with a second session running the identical suite from another worktree. The
retry collided with a third session, both blocked in `pg_stat_activity` on
`Lock / relation` with one `TRUNCATE` waiting on the other. On a private
database the same commit returned `1557 passed`. So a suite that fails only
while a critic is out is the cluster, not the branch. Give a concurrent run
its own database rather than re-running into the same collision, and know that
`test_live_state_ledger_provenance.py` hardcodes `meta_supreme_test` for the
TEMP privilege check, so that one test alone must run against the real name.

**Check `PYTHONPATH` before running anything in a worktree.** The inherited
value points at the main checkout, so pytest imports the parent's code while
the run appears to be testing the worktree. Same shape as the wrong base
commit above: a green that means nothing. Set it to absolute worktree paths.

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

**A `scanner` cannot reach a connector.** Its tools are Read, Grep and Glob, so
it has no MCP tool and no `ToolSearch` to load one. Found 2026-10-31, when a
sweep of all 25 TSWS workflows on the VPS n8n instance by 25 scanner agents
returned 25 failed reads and 2.7 million tokens of repository evidence by the
run's own tally, each row saying honestly that the live read was not made. A
read of n8n, Drive, Airtable or any other connector is the main session's or a
`general-purpose` agent's (a built-in type with no file in `.claude/agents/`,
so the definition rule below does not reach it; measured the same day, when the
Drive guide sweep's 39 readers and verifiers ran as `general-purpose` and read
Drive over MCP), and a workflow that needs one says so in its agent type.

Pass `agentType` on every `agent()` call and leave `model` unset, so the
definition decides the tier: a model named in the script outranks the one in
the definition. Pass `isolation: 'worktree'` on every editor and verifier call
too. Both definitions set it, but no page says a workflow honours that field,
so the script does not rely on it.

The main session writes the script and reads only what survived verification.
A workflow returns its confirmed findings and its unverified ones, each
unverified one with the reason it could not be settled. Refuted findings are
dropped, and the script logs how many.

`.claude/settings.json` sets `worktree.baseRef` to `head`, so a worktree should
start on the parent's HEAD rather than on `origin/main`. Every editor still
echoes `git rev-parse --short HEAD` first, because that echo is the proof. The
other two traps under "Running a critic" still apply: put `PYTHONPATH` on each
command line, since shell state does not carry between commands, and never let
two agents run against the shared `meta_supreme_test`. Editors run only checks
that need no database. Anything that does runs one agent at a time, in a plain
loop in the script, never inside `parallel()` or `pipeline()`.

An editor commits its one fix on a branch named for its finding and returns the
sha. Worktrees share one object store, so the main session can cherry-pick that
sha directly. It takes only the edits whose finding survived verification, one
at a time, and after each one a fresh verifier re-runs the failing check before
the fix is reported as done.
