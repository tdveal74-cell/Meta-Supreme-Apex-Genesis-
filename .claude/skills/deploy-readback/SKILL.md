---
name: deploy-readback
description: Verify what this estate's five production surfaces are actually serving (Railway api, presence and scheduler-cron, and two Vercel projects), and diagnose Vercel deploy-quota exhaustion. Load before claiming anything is deployed or live, when asked whether production is current, when a Vercel deploy is blocked or skipped, when promoting a deployment to production, or when a status doc claims a deployment state. Compiled from the 2026-08-26 session where green previews were reported as production while all three surfaces sat stale.
---

# Deployment read-back

Merging is not deploying. A green check is not a live surface. This skill is
how to find out what production actually serves, and how not to repeat the
2026-08-26 failure where "Ready" statuses were reported as shipped while
production had not moved for hours.

## Rule zero: a claim of live is worth only the evidence attached to it

Never report a surface as deployed without a read-back that names the
deployment id, its state, and its commit. "The workflow passed" and "the PR
merged" are not deployment evidence. If the evidence cannot be produced, the
honest answer is "unverified", not an optimistic one.

## Reference files

Everything below was moved out of this file verbatim. Read the one that matches
the question before answering it.

| File | Holds | Read when |
|---|---|---|
| `references/railway-surfaces-and-deploy-rules.md` | How the surface count went wrong, builder (Railpack vs Dockerfile), Railway creating no deployments, `checkSuites`, a service pinned to one commit, per service deploy rules, reading Railway migrations | Before saying what a Railway service built, deployed or skipped, or after any merge |
| `references/presence-health-and-livekit.md` | The presence `/health` keys, container reachability, `livekit_configured` and silence | Before any claim about presence wiring or whether DEVON can speak |
| `references/vercel-quota-and-ignorecommand.md` | Plan reading, free plan cap, the `ignoreCommand` and its fail open guard, preview behaviour | Before diagnosing a Vercel skip or refusal, or changing an `ignoreCommand` |
| `references/vercel-skips-and-account-blocks.md` | CANCELED vs cap vs "Account is blocked", the five recorded blocks, verifying a skip by hand, quota resets | When a Vercel deployment is absent, CANCELED, refused or blocked |

## Procedure

1. Count the surfaces from `list-services` and `list_projects`, not from the
   table below.
2. For each Railway service read `get-service-config` (its `source` block first,
   then `build.builder` and the Dockerfile path), then `list-deployments` and
   the deploy logs. MUST read `references/railway-surfaces-and-deploy-rules.md`.
3. For presence, read `GET /health`. MUST read
   `references/presence-health-and-livekit.md` before claiming anything about it.
4. For each Vercel project read `list_deployments` and check `target` on every
   deployment before reading `state`.
5. If a deployment is missing, CANCELED, refused or blocked, MUST read
   `references/vercel-quota-and-ignorecommand.md` and
   `references/vercel-skips-and-account-blocks.md`, then verify a skip by hand
   against `git diff --stat`.
6. Re-read the state just before publishing, and report each surface
   separately in the format at the end.

## Hard rules

- Never report a surface as deployed without a read-back naming the deployment
  id, state and commit. Unverified is an acceptable answer.
- Never handle the production `DATABASE_URL` to run a migration by hand; it runs
  through Railway's `preDeployCommand`.
- Never use the Railway `redeploy` tool to pick up a new commit.
- Never describe the `ignoreCommand` as making commits free against the cap, and
  never read the plan or the quota from this skill: read `list_teams` and the
  dashboard Usage page.
- Never predict what a merge or a pull request will deploy or skip from path
  reasoning; read the deployments.
- Never push an empty commit, redeploy, or retry to clear a Vercel "Account is
  blocked"; only a human on the Vercel account clears it.
- A healthy looking presence `/health` is not proof that audio works.
- For presence, check which commit the service is actually running before
  concluding anything.
- Do not read a Vercel preview skip as evidence about what production serves.
- Do not read a skipped or cancelled build as a broken rule, two projects
  disagreeing as one of them being wrong, or one push's outcome as a prediction
  of the next. An ignored build is recorded as CANCELED: do not report it as a
  problem and do not try to force the build.
- To test whether a build runs, use a real commit, never an empty one.
- Count the Vercel projects before diagnosing a refusal: the daily cap is
  account wide.

## The five surfaces

| Surface | What it serves | How to read it |
|---|---|---|
| Railway `api` | The FastAPI app, the ledger, migrations | `list-deployments`, then `get-logs` on the deployment id |
| Railway `presence` | DEVON's voice and live inference, code in `apps/presence` (the service's root directory is `.`): `POST /tts`, the WebSocket lane, LiveKit tokens | `list-deployments`, then `GET /health` on the public host, which a container CAN reach since 2026-09-16 (see below) |
| Railway `scheduler-cron` | The scheduled lane, `python dispatch.py` on a `*/5 * * * *` cron | `list-deployments`; it carries no public host of its own to read back |
| Vercel `meta-supreme-apex-genesis-web` | The web app and Command Center, root `apps/web` (recorded as `meta-supreme-web` until 2026-09-02; that project no longer exists) | `list_deployments` for the project |
| Vercel `devon-soul` | The phone lane, root `deploy/soul` | `list_deployments` for the project |

## The trap that caused the failure: `target`

A Vercel deployment carries a `target` field.

- `target: "production"` is production.
- `target: null` is a **preview**. It is not live on the production domain no
  matter how green it looks.

On 2026-08-26 every recent deployment on both projects read `READY`, and every
one of them was a preview. Production was several commits behind on both
surfaces, and the report said shipped. **Check `target` on every deployment
before drawing any conclusion from `state`.** A `READY` preview and a `READY`
production build are indistinguishable unless you look.

The same applies to the production domain. The build URL
(`*-tdveal74-5020s-projects.vercel.app`) is not the production domain, and
passkeys bind to the production hostname through `PASSKEY_RP_ID`. A sign-in
that works on one will fail on the other.

## Redeploying Railway: do not use `redeploy`

The `redeploy` tool reuses the existing build, so it re-ships the **same, stale
commit**. To pick up a new commit, use the Railway agent to create a fresh
deployment from the current head.

## Promotion costs a build

Promoting a preview to production in the Vercel dashboard **builds a new
deployment** using the production environment. The dialog says so. It does not
reuse the existing build and it is not free against the cap.

`npx vercel promote` from a session will fail with "No existing credentials
found" and is not worth pursuing; promote from the dashboard.

## Write it back

Both failures of 2026-08-26 were the same shape: a document asserting a state
that reality had since left behind, with nothing writing back. The deletion
protection line and the deployment line were each stale the moment they merged.

So when a read-back changes what is true, **amend the artifact that claims
otherwise in the same arc**, and say plainly whether the new line is something
this repository verified or something stated by a person. A reader who needs
certainty should be told where to go and check.

## Report format

State each surface separately, and never merge verified and unverified into one
optimistic sentence.

```
Railway api      LIVE   deployment <id> SUCCESS <time> on <commit>, migration <rev> applied
Railway presence LIVE   deployment <id> SUCCESS <time>; /health speech=cartesia livekit_configured=false breaker=closed
meta-supreme-apex-genesis-web LIVE   <dpl_id> READY target "production" on <commit>
devon-soul       STALE  production still on <commit>; current main is <commit>
```

External operating surfaces (Claude, ChatGPT, Codex, connected apps, scheduled
tasks) report `contract_ready` with `live_verified: false` until each returns
its own receipt. That is correct behaviour in the CapabilityDock, not a fault.
No invented green.
