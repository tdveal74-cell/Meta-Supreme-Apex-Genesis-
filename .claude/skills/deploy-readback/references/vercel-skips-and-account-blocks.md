# Reading skipped builds, account blocks and the cap

Moved verbatim from SKILL.md. Read when a Vercel deployment is CANCELED, refused, blocked, or absent.

### Reading a skipped build correctly

An ignored build is recorded as **`CANCELED`**, and the Vercel bot comments
"Skipped Deployments / Ignored" with the deployment ids. That is the rule
working rather than a failure, so do not report it as a problem and do not try
to force the build.

A refusal looks completely different and names itself:

```
Deployment failed for project <name> with the following error:
Resource is limited - try again in 24 hours
(more than 100, code: "api-deployments-free-per-day").
```

Distinguish them by evidence, never by assumption:

| Appearance | Means |
|---|---|
| `CANCELED` plus an "Ignored" bot comment | The `ignoreCommand` skipped it. Correct. |
| A bot comment naming `api-deployments-free-per-day` | The cap. Nothing will deploy until the window rolls. |
| A commit status reading **"Account is blocked"** | An account-level block. See below. Not the cap, and not a build failure. |
| A build that ran and reached `READY` | There was headroom **at that moment**. See below. |

### An account block is a third thing, and it looks like neither

Seen five times: 2026-09-02 into 2026-09-03, again on 2026-09-04, again
on 2026-09-05 from some point between 18:55Z (the last record created on both
projects, commit 21caa65) and 19:23Z (the push of 88a002d, which created
none), again on 2026-09-15 between 22:52:51Z and 23:35:20Z, and again from
2026-09-16 into 2026-09-17. The Vercel commit statuses on the head read
`failure` with the description **"Account is blocked"**, pointing at
`https://vercel.com/knowledge/why-is-my-account-deployment-blocked`.

This paragraph said three until the fourth and four until the fifth. The fourth
killed the comfortable reading: it was the first block recorded after the
account moved to Pro, so a block is not the free plan and upgrading did not stop
it. The fifth is the expensive one, and it is written up below. Five
occurrences in a fortnight is a recurrence rather than an incident, and nothing
in the tooling has ever named a reason for any of them. Why it keeps happening
is unanswered here, and it is worth Tee asking Vercel rather than each session
re-deriving the same diagnosis.

### The fifth block, 2026-09-16 into 2026-09-17, and what it stranded

The one the earlier entries warned about and none of them had seen. Both
projects created their last record at **2026-09-16 22:58:52Z** on `ce70236`.
The next commit to main, `550479a` at 2026-09-17 01:50:57Z, created none, and
neither did anything after it.

**It cleared, and this is the first time the clearing was established by a
deliberate test rather than noticed in passing.** Tee said the account was
unblocked at about 18:00Z. The last hard evidence of the block was an
"Account is blocked" status on `e97614d` at 16:52:55Z, and no push had happened
since, so his word could not be confirmed from records that did not exist yet.
A real commit was pushed at 19:07:12Z for that purpose, and both projects
created records within three seconds, `dpl_4QPUZuxzsq5TgdeGDDszWfWsLbYi` and
`dpl_6avX6GyU3mAXPAyCDsvk6DDouHxx`. The gap in records therefore ran 20 hours
and 8 minutes, from 2026-09-16 22:58:52Z to 2026-09-17 19:07:13Z, and the block
itself lifted at some unrecorded point between 16:52:55Z and 19:07:13Z. Against
the ninety seven minutes of the only other occurrence this file can time, treat
neither as typical; two measurements are not a distribution.

**Use a real commit for that test, never an empty one.** There is always
something honest to push when a read-back has just been done, because the
read-back itself usually finds something this file or a status doc claims
wrongly. This one found two.

**And the clearing deploys nothing by itself.** A block lifting does not
replay the commits it refused. Production stayed exactly as stale after 19:07Z
as before it, on both surfaces, and the owed work below shipped only when a
later commit reached main. So when a block clears, the next question is never
"is it green now" but "what is still owed, and what will carry it".

Both strands shipped later the same evening, unforced, on the first merge that
touched each project's paths. `53b3f48` merged at 22:47:31Z, the web project's
ignore step compared it against `f0f1e7e` and found all ten push to talk files,
and `dpl_F89tEYKtgLgFSMkG7j8BV8CssYua` went READY at 22:48:27Z. `d8d7144`
merged at 22:56:29Z and `dpl_EqbcffbHERX1URRkjY4o4suApUrZ` built `devon-soul`.
The web production build on `d8d7144` was skipped, correctly, because
`53b3f48..d8d7144` is empty over its four watched paths. The push to talk build
was therefore merged at 04:23Z and served from 22:48:27Z, 18 hours and 25
minutes later, with CI green throughout.

Unlike 2026-09-15, this one did not run through a quiet window. It stranded a
real production change on BOTH surfaces, which is the shape the 2026-09-15
entry named as the thing to watch for:

| surface | last READY production | owed to it at 18:00Z on 2026-09-17 |
|---|---|---|
| `meta-supreme-apex-genesis-web` | `f0f1e7e`, 2026-09-16 14:28:12Z | `dce4f23`, merged as PR #262 at 04:23Z: 10 files, 1,312 insertions, the whole push to talk build including `usePushToTalk.ts`, `lib/presence/capture.ts`, `public/presence/capture-worklet.js` and `scripts/capture-check.mjs` |
| `devon-soul` | `94de84b`, 2026-09-16 12:25:30Z | `550479a` and `926098d`: `services/devon/vault.py`, 57 insertions |

So for those nineteen hours the presence page's microphone lane was merged,
green in CI, and not served by production, with nothing anywhere reporting a
problem. GitHub Actions ran and passed on every one of those commits. The only
evidence was an absence in `list_deployments` and a commit status nobody reads
as a deployment fact.

**The lesson to carry, beyond the block itself:** when CI is green and a merge
is recent, that says nothing about whether the surface serves it. Run the owed
check in this file against the last READY production deployment rather than
against main's HEAD, and run it whenever a block is suspected, not only when
somebody asks what is live.

The 2026-09-15 gap is the cleanest recorded instance of the signature, because
five pushes landed inside it. Both projects created their last record at
22:52:51Z on `cb8de0e`. `b2d6f4a` at 23:35:20Z, `5906af9` at 23:48:53Z,
`70bbf04` at 23:55:51Z, `bada32e` at 23:58:59Z and `122f0e3` at 00:06:55Z each
created no deployment record on either project, while GitHub Actions ran and
went green on the same commits. Actions green and Vercel silent, at the same
time, on the same head, is what a block looks like.

**It cleared, and the clearing was read the same way.** The merge of PR #231
at 00:29:48Z created four records within a minute, two per project, on
`e71f215`. That is the verification this section prescribes: a record
appearing, not a status turning green. The block therefore ran roughly 97
minutes, from some point after 22:52:51Z to before 00:29:53Z. It is the only
one of the four whose duration this file can state, so treat it as one
measurement rather than a typical length.

Two things that window is worth remembering for. Nothing was stranded by it:
checked from each project's own `ignoreCommand` paths, no commit in the whole
40-record window touched `apps/web`, `packages/ui` or the lockfiles, so every
ignored production build in it was a correct skip. And `devon-soul` production
built to READY on the merge rather than skipping, because that merge carried
`deploy/soul/services/devon/vault.py`, which is the shape worth watching: a
block that had lasted into a `deploy/soul` change would have held a real
production update, silently, with only an absence to show for it.

That is exactly what the fifth block did, on both projects at once, and it is
written up in its own section above.

**A cleared block does not ship what it held, and the next push to main does.**
The comparison base is the last successful deployment, so the owed diff
survives intact and the first build after the block carries the whole of it.
Both projects did exactly that: `53b3f48` merged at 22:47:31Z, compared against
`f0f1e7e`, found all ten web files and went READY at 22:48:27Z, and `d8d7144`
merged at 22:56:29Z and built `devon-soul`. The web project's production build
on `d8d7144` was then skipped, correctly, because `53b3f48..d8d7144` is empty
over its four watched paths. Nothing had to be forced.

Do not reach for Redeploy: it rebuilds the commit of the record it starts from,
and during a block no record was created for the commits that matter, so the
newest thing it can rebuild is the stale one already live. A branch push is no
use either, because a preview's comparison base is that branch's own last
deployment rather than production.

**And re-read the state immediately before publishing a claim about it.** The
2026-09-17 read-back was written at 22:46Z saying both surfaces were stale with
a measured payload owed to each. It was right at 22:46Z and wrong by 22:48Z,
because another session merged PR #270 in between. A block ending is exactly
when several sessions ship at once, so a read-back taken during one has the
shortest useful life of any claim in this file.

It is not the daily cap. The cap names itself (`api-deployments-free-per-day`)
and it is a refusal of one deployment; a block is account wide and the tooling
never names a reason. It is not a build failure either, so re-running, pushing
an empty commit, or changing code does nothing. **Only a human on the Vercel
account can clear it.**

**Its signature is the absence of records.** While blocked, no deployment
record of any kind is created on any project, so `list_deployments` simply has
a gap. On 2026-09-02 that gap ran from 22:39Z to 13:16Z the next day on both
projects. That absence is the tell, because a blocked account and a quiet
account look identical in every status field.

**So that is also how you verify it cleared**, and it is stronger evidence than
any status turning green: push, then check that a deployment record was created
at all. `CANCELED` is enough. On 2026-09-04 the merge of PR #132 created
records on both projects at 19:24:57Z, which settled the block without needing
a successful build.

**Merging past a block is correct; shipping past one is not.** The `ci.yml`
workflow is the merge gate, and these statuses are third-party. But while a
block stands, nothing in the estate can deploy, so anything owed to a surface
stays owed and silent. Say so, and check what is owed rather than assuming.

### Verify a skip yourself rather than trusting it

`CANCELED` means the rule chose to skip. It does not prove the rule was right,
and a wrong skip is the expensive failure. Read each project's real
`ignoreCommand` out of its own `vercel.json` (not out of this file, which can
go stale) and run the same comparison by hand, from the commit of the last
deployment that actually built to `main`:

```
git diff --stat <last built commit> <main> -- <that project's paths>
```

Empty means nothing is owed and the skip was correct. Anything listed is owed
to production and nothing will tell you. Done on 2026-09-04 for both projects
against `edaf03e`: both empty, both surfaces correct at a commit behind main.

**A build succeeding does not mean the cap has reset.** The window is rolling,
so a slot ageing out lets one or two builds through while the account is still
over its daily count. On 2026-08-26 a promotion built successfully at 11:10 and
was read as proof the quota had reset; a deployment was refused at 12:15. One
success is a point, not a trend, and it says nothing about the next request.

There is no quota-remaining endpoint in the available tooling. Read behaviour,
say plainly that you are reading behaviour, and point at the dashboard Usage
page for the actual number rather than inferring one. If asked whether the
quota has reset, the only honest answers are a refusal seen (no) or a
dashboard reading (yes); a recent success is neither.
