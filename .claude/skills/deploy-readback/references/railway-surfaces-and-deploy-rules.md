# Railway surfaces and deploy rules

Moved verbatim from SKILL.md. Read before saying what a Railway service is building, deploying or skipping.

This section said **three** until 2026-09-09 and **four** until 2026-09-16, and
each correction came the same way: somebody counted from the estate instead of
reading this list. The presence service was the fourth, found by a critic on
2026-09-09; it has been on its own Railway host since PR #188,
`apps/web/lib/api-base.ts:26-29` hardcodes its production URL as the fallback,
and DEVON's voice reaches Tee through it and through nothing else.

`scheduler-cron` is the fifth, found on 2026-09-16 by a session that called
`list-services` on the Railway project while reading production back. Railway
answers with four services, `api`, `presence`, `scheduler-cron` and `Postgres`,
and only two of them were named here. It deploys from the same commit as `api`
and it had been deploying the whole time, unwatched by this file.

**So count the surfaces from `list-services` and `list_projects`, never from
this table.** Twice now the table has been the thing that was wrong, in the file
whose whole job is knowing what production serves, which is exactly the
count-from-the-lane miss CLAUDE.md's first law describes.

**WHAT RAILWAY BUILDS IS A SETTING, AND IT WAS NOT WHAT CI BUILT.** Read on
2026-10-31, every live deployment of the three services had been built with
Railpack from the repository root, on Railpack's default Python, 3.13.16, while
CI built the Dockerfiles on 3.12: the job named "Railway container contract"
tested an image Railway never built. Read from `get-service-config` and the
build logs, and confirmed by two independent verifiers. Tee ruled that day to
point Railway at the Dockerfiles, `infrastructure/docker/Dockerfile.api` for
`api` and `scheduler-cron` and `infrastructure/docker/Dockerfile.presence` for
`presence`. The switch is a setting changed one service at a time, so this file
cannot say which services have it. **Read `build.builder` and the
Dockerfile path from `get-service-config` before saying what an image contains**,
and read a build log for the `FROM` line: a builder flipped back in the dashboard
reopens the gap, and no check in this repository would notice.

All three were switched on the evening of 2026-10-31 and read back at commit
`f2f3ccc`. `scheduler-cron` deployment `85c548c6` (20:56Z) and `api` deployment
`22a45f34` (21:23Z) each logged `load build definition from
infrastructure/docker/Dockerfile.api` and `FROM ... python:3.12-slim`;
`presence` deployment `2edce5d4` (21:24Z) logged the same from
`Dockerfile.presence`. That is what was read that evening, not a guarantee this
file can keep.

Two things changed with the builder. Under a Dockerfile the service's start
command replaces the image's command in exec form, which expands no variables
(Railway's own page, "Set a Start Command"), so `api` and `presence` were given
`/bin/sh -c "exec uvicorn ... --port $PORT"`; both deploy logs then read
`Uvicorn running on http://0.0.0.0:8080`, so the variable expanded. And
`presence`'s watch patterns were set for Railpack; they now also name
`infrastructure/docker/Dockerfile.presence`, so a change to that file alone
deploys the voice lane.

**RAILWAY CAN STOP CREATING DEPLOYMENTS ALTOGETHER, AND NOTHING ANNOUNCES IT.**
On 2026-10-31 Railway created no `api` or `scheduler-cron` deployment at all,
in any status, from 06:08:42Z until 20:54:35Z, across nine merges to main,
while `presence` logged a SKIPPED row for each of them at push time, so the
pushes were reaching Railway. Confirmed by an independent verifier, which found no staged
change, no watch pattern, no config file and no skip marker to explain it.
Tee reported that Railway fixed it. The cause was never established here.
After a merge, read `list-deployments` for `api` and `scheduler-cron` and
expect a row for the merge commit: a SKIPPED row is a skip, and no row at all
is this failure. It cost nothing that day only because eight of the nine
merges touched no runtime path and the ninth changed only a Dockerfile no
running service was built from.

**`api`'S `checkSuites` WENT FALSE FOR AN EVENING AND IS BACK ON.** On
2026-10-31 it read true at about 18:50Z, and the next read, at 21:22:21Z, gave
false, nine seconds after a session's own `update-service` call on `api` (start
command and Dockerfile path only) returned. What changed it is unverified:
Railway's fix for the outage above, the unknown hand that switched `api`'s
builder before 21:01Z, and that call are all candidates, and no read between
18:50Z and 21:22Z separates them. While it read false, the merge of PR #461
created an `api` deployment about three seconds after the merge, live about 39
seconds after it, while that commit's CI ran on for another twelve minutes.
If an `update-service` call is the cause, every such call on `api` can turn the
gate off, so read `checkSuites` back after one. Tee ruled to
turn it back on. A change staged through Railway's agent, which a staged-changes
read showed only as `Source: "" to "{}"`, was committed and left the gate off;
Tee then flipped the "Wait for CI" toggle under the service's Source settings,
and it read true at 22:12Z. So set this toggle in the dashboard, not through the
agent, and read it back. Railway's docs say the toggle shows in service settings
when a workflow runs on push to the deployed branch, and that the feature needs
the Railway GitHub App's updated permissions accepted at
github.com/settings/installations. The restored gate held the next merge: `api`
deployment `6d110ce6` for `b9422ef` sat WAITING from 22:34:57Z and went SUCCESS
at 22:49:13Z, after that commit's CI passed, while `scheduler-cron` built it at
once.

**A SERVICE CAN BE PINNED TO ONE COMMIT, AND THEN IT FOLLOWS NO PUSH AT ALL.**
Found 2026-11-26 by the read-back after PR #494 and PR #493 merged. Railway
`presence` carried `source.commitSha: 15d1924...` beside `branch: main` in
`get-service-config`, while `api` and `scheduler-cron` carried no `commitSha`.
With the pin in place the service created NO deployment row of any status,
SKIPPED included, for the three commits that reached main after 2026-11-06:
`1347ef3` (2026-11-22, `services/devon/show_registry.py`, inside its watch
patterns), `cce39d9` (the dnspython 2.9.2 pin in `requirements.txt`, inside
them) and `bf9b7f3` (outside them). `api` and `scheduler-cron` each created a
row for all three. So the presence image still carried dnspython 2.9.0 while
the audit lane read green, and a read-back that took the `api` row as the
estate's would have reported presence redeployed. The running code was
unchanged by the freeze, because no `apps/presence` file had moved since the
pin, and the CVE's vector is not reachable from presence; the cost was
posture, confirmed by an independent verifier before it went to Tee.

How the pin got there is not settled: every 2026-11-06 presence row reads
`meta.reason: deploy` under the same creator, and nothing in the records names
a pin. Tee ruled on a card, "Clear the pin now". `connect-service-source`
with `repo` and `branch` and no `commitSha` cleared it live at 19:11:01Z;
`update-service` cannot, because it does not handle the source. The read back
after the call: `source` became `{branch: main, rootDirectory: ., checkSuites:
false}`, the builder, Dockerfile path, watch patterns and start command were
untouched, `api`'s `checkSuites` still read true, and deployment `0be15e50`
built `bf9b7f3` from `Dockerfile.presence` with `dnspython-2.9.2` in its pip
line and went SUCCESS at 19:11:54Z, container started 19:11:50Z, `/health` 200
at 19:12:46Z with the same eleven keys as before.

So the read-back of a Railway service starts with its `source` block, not its
deployment list: a `commitSha` there means the rows below it stopped on
purpose or by accident, and a merge that should have deployed it did not. A
pin that Tee set and wants is fine; a pin nobody can account for is this
finding again.

**THE THREE RAILWAY SERVICES DO NOT DEPLOY ON THE SAME RULE, AND ONE OF THEM
STOPPED WHEN CI WAS RED.** Read from `get-service-config` on 2026-09-16, because
this file had said `scheduler-cron` deploys from the same commit as `api`, and
that is only true while CI is green.

| service | `source.checkSuites` | `build.watchPatterns` |
|---|---|---|
| `api` | **true** | none, so every commit to main |
| `scheduler-cron` | false | none, so every commit to main |
| `presence` | false | `apps/presence/**`, `services/**`, `requirements.txt` |

`checkSuites: true` means Railway holds the `api` deploy until GitHub's check
suites finish, and **SKIPS it outright when they fail**. Measured the same day,
twice, on the same pair of commits. Main went red on `71f96e2` and `api`'s
deploy sat WAITING from 08:30:08Z and then turned SKIPPED at 08:35:58Z, so that
commit never reached the API at all. The fix merged as `2ca6ec1`, `api` sat
WAITING from 08:39:07Z, CI run 827 passed at 08:45:08Z, and the deploy went
SUCCESS at 08:46:03Z, one minute later.

`scheduler-cron` has no such gate. On that same red commit it deployed anyway,
SUCCESS at 08:35:07Z, so for ten minutes the cron lane was running `71f96e2`
while the API was still serving `c0a2ea9`. **A red main splits the two apart
rather than freezing both**, and nothing announces it. So when CI on a merge
commit is red, do not report the estate as simply stale: say which service took
the commit and which one refused it.

`presence` is the only service with watch patterns, and `services/**` is in
them, so a change anywhere under `services/` deploys the voice lane. That is
wider than it looks: adding `services/devon/data_tables.py` triggered a
presence rebuild on 2026-09-16.

## Reading Railway

Railway does not show a commit in the deployment list the way Vercel does.
Confirm the migration actually ran by reading the deploy logs for the alembic
line, for example `Running upgrade 011_passkeys -> 012_live_state_ledger`.
That line is the proof the schema moved; a `SUCCESS` status alone is not.

Migrations run through Railway's `preDeployCommand` (`alembic upgrade head`),
configured in the Railway dashboard rather than in repo config. **This is
deliberate: never handle the production `DATABASE_URL` to run a migration by
hand.** The existing hook already has the credential and already runs at the
right moment.

Railway legitimately sits behind main when the intervening commits cannot
change the container (docs, `vercel.json`, CI workflow files). Say so with the
reason rather than treating it as drift.

**That is true of `presence` only.** It is the one service with watch
patterns, so it records SKIPPED on a commit outside them. `api` and
`scheduler-cron` have none and build every commit to main, docs included,
which the table above already says. A session forgot it on 2026-10-11 and
told Tee on a merge card that a docs-only merge would redeploy no Railway
service; the records-only merges of PR #324 and PR #325 each produced a fresh
`api` and `scheduler-cron` deployment. Rebuilding identical code is harmless.
Predicting it wrong is the first law's failure, so read `list-deployments`
before saying what a merge will deploy.
