# Vercel quota, ignoreCommand and preview builds

Moved verbatim from SKILL.md. Read before diagnosing a skipped, refused or surprising Vercel build, or before changing an ignoreCommand.

## Vercel quota

**The plan has moved and this line has been wrong once already. Read it, never
assume it.** On 2026-09-04 `list_teams` reported `"plan": "pro"` for
`tdveal74-5020s-projects` and this file said so flatly. On 2026-09-17 at 18:00Z
the same call reports **`"plan": "hobby"`**. The reason was unknown when that
was written and is not any more: Tee said in session on 2026-09-22 that he
downgraded it deliberately, and that it is unrelated to the Cerebras billing
lapse the same window contains. Recorded here so nobody re-derives it, and so
nobody reads the two as one event again.

What follows from the reading rather than from the reason: the free plan's 100
deployments a day is a live constraint again, not history, and the
`ignoreCommand` in both project roots is load bearing rather than a leftover.
The account also carries NINE Vercel projects as of that read, seven of them
unrelated to this repository, and a per day cap is an account cap, so builds
from `psyclehouse`, `editforge` and the rest spend the same allowance as these
two. That was never true of the Pro reading and is worth knowing before anybody
diagnoses a refusal here.

Read the plan from `list_teams` every time, and read the actual number from the
dashboard Usage page, because there is still no quota endpoint in the tooling.

The rules below survive the plan change on their own merit. A wrong skip ships
stale code silently whatever the plan is, and that is the failure worth
preventing, not the cost of a build.

**How the free plan cap got exhausted:** before 2026-08-26 both projects
rebuilt on every commit to every branch regardless of whether the change could
affect them. One docs-only commit produced four builds that could not have
differed from their predecessors. The cap was then reached while shipping
almost nothing, and it blocked the production deploys that mattered.

**The mitigation, already shipped:** each project root carries a `vercel.json`
with an `ignoreCommand`. Vercel runs it before building; **exit 0 skips, any
other exit builds**. Call it a mitigation rather than a fix: it reliably stops
the build, and whether it stops the deployment being counted is unproven. See
"What the ignoreCommand does and does not save" below.

```
if [ -z "$VERCEL_GIT_PREVIOUS_SHA" ] || ! git cat-file -e "$VERCEL_GIT_PREVIOUS_SHA^{commit}" 2>/dev/null; then exit 1; fi
git diff --quiet "$VERCEL_GIT_PREVIOUS_SHA" HEAD -- <that project's paths>
```

**The comparison base is the load bearing part.** `VERCEL_GIT_PREVIOUS_SHA` is
the commit of the last successful deployment, which Vercel exposes only when an
ignore step is configured. The first version of these rules compared `HEAD^`
with `HEAD`, which asks "did this one commit touch my paths" when the question
that decides a build is "does what production is serving differ from main".
Those agree only while every build actually runs.

They came apart on 2026-08-26. The cap refused the build carrying
`apps/web/components/devon/DevonChat.tsx`, so it became owed; the next merge
touched nothing under `apps/web`, so the old rule skipped it, and would have
skipped every later commit that also missed those paths. The change sat
stranded in main, production served without it, no check failed, and the skip
was reported as success. `devon-soul` escaped only because the next merge
happened to touch `deploy/soul`, so it built and carried its own owed change
along; luck is not a mechanism.

**The rule fails open, deliberately, against this repository's usual
direction.** No previous SHA, or one this checkout does not contain, means
build. A needless build costs one deployment. A wrong skip ships stale code and
says nothing, and the silence is what makes that expensive.

`meta-supreme-apex-genesis-web` deliberately watches beyond its own root: it imports
`@meta-supreme/ui` from `packages/ui` in `tailwind.config.ts` and
`app/layout.tsx`, so a theme change touching no file under `apps/web` still has
to rebuild. Narrowing that rule would ship a stale brand and the skip would be
silent. `devon-soul` needs no widening because it vendors everything it uses.

**If you change either rule, prove it cannot silently skip a real change.** A
false skip ships stale code with no failure anywhere.

### What the ignoreCommand does and does not save

It saves the build: no build minutes, no build time, and no risk of shipping a
rebuilt artifact nobody asked for.

**It probably does not save the deployment count.** The cap's error code is
`api-deployments-free-per-day`, which counts deployments *created*, and an
ignored build is still a created deployment record. On 2026-08-26 four ignored
deployments were created between 11:49 and 12:07, and the next deployment at
12:15 was refused outright. That sequence is consistent with ignored
deployments counting.

This is read off behaviour rather than off Vercel's accounting, so treat it as
the working assumption and not a settled fact. The safe posture either way:
**do not describe the ignoreCommand as making commits free.** It makes them
cheap in build time. Whether it makes them free against the daily count is
unproven, and the optimistic reading is the one that burned this estate.

### A preview builds when the BRANCH has no previous deployment

The fail-open guard is not only a safety net for damaged history: it fires
whenever a branch ref has no deployment behind it. `VERCEL_GIT_PREVIOUS_SHA` is
then empty, the guard exits 1, and the build runs no matter what the commit
touched.

**The condition is the branch ref's deployment history, not the branch's
novelty, and in this repository those come apart.** The convention here is to
recycle the designated branch name after every merge, restarting it from
`origin/main` and force pushing. Vercel keeps that ref's deployment history
across the force push, so the second and later lives of a recycled branch have a
previous SHA from the outset and the guard never fires. PR #93 proved it: its
very first push recorded Ignored on all three active projects, on a branch name
that had already carried PR #92. Saying "a new branch always builds" would have
predicted a build there and been wrong.

**So do not predict either outcome on a pull request from path reasoning.** On
2026-08-27 a docs-only commit was pushed to a genuinely fresh branch with a PR
body claiming both Vercel projects would correctly skip. All three active
projects built previews. Nothing was broken; the prediction applied
production-branch reasoning to a first preview. The build log settles it in one
line, and is the only honest way to tell a fail-open build from a rule failure:

```
Running "if [ -z "$VERCEL_GIT_PREVIOUS_SHA" ] || ! git cat-file -e ..."
Running "vercel build"
```

The rule ran and chose to build. Contrast a genuine skip, where the
`ignoreCommand` line is followed by the build being ignored rather than by
`vercel build`.

**From the second push onward the comparison base is the branch's own last
deployment, not production.** The same PR proved it: push two touched only the
skill file, and all three active projects recorded Ignored, because
`VERCEL_GIT_PREVIOUS_SHA` then pointed at push one on that branch. So a preview
skip means "nothing changed since I last built this branch", which is a
different question from the one a skip on `main` answers. Do not read a preview
skip as evidence about what production serves.

Practical consequences. A preview building on a docs-only PR is expected and is
not evidence the rule is broken. A branch's first ever push costs one build per
active project regardless of its paths, which is worth knowing when the daily
cap is near; a recycled branch does not, which is a quiet argument for the
recycling convention. And the skips worth auditing are the ones on **main**,
where the comparison base is production and a wrong skip ships stale code.

**Two projects can answer differently on the same push, and that is still the
guard rather than a broken rule.** On 2026-09-04, PR #133 pushed `d032283` to
`claude/github-repo-install-5wtko6`, a records-only commit touching neither
project's paths. `devon-soul` recorded Ignored. `meta-supreme-apex-genesis-web`
built a preview to READY.

What is proven, from the build log and from git:

- The web rule ran and chose to build. Its log reads `Running "if [ -z
  "$VERCEL_GIT_PREVIOUS_SHA" ...` and then `Running "vercel build"`, which is
  the fail-open signature, not a skip.
- It cannot have been a path match. `f476195..d032283` and `edaf03e..d032283`
  are both empty over `apps/web`, `packages/ui`, `pnpm-lock.yaml` and
  `pnpm-workspace.yaml`, so no plausible comparison base would have built.
- So the guard fired: either the previous SHA was empty or `git cat-file -e`
  could not find it in the checkout.
- The difference between the two projects lines up with how far back each one's
  last successful deployment sits. The web build restored cache from
  `XeMEfHQZju83jE28yW2aovwk9Voq`, the production deployment on `f476195`, many
  commits back, while `devon-soul` last built successfully at `edaf03e`, which
  is `d032283`'s immediate parent.

What is **not** proven: that the shallow clone is why `git cat-file -e` failed.
That is the obvious explanation and it fits every observation here, but the log
does not echo `VERCEL_GIT_PREVIOUS_SHA` and nothing in the tooling reports the
clone depth, so it stays a hypothesis. Settling it would mean changing the
`ignoreCommand` to echo the variable, which costs a build and has not been
done.

**The next push settled that it is not stable, and did not settle why.** Three
minutes later `ec8ccd1` went to the same branch, another records-only commit,
and **both** projects recorded Ignored, the web one included. So the same
branch produced a build and then a skip on consecutive pushes with nothing
relevant changing in the diff. The one thing that did change is that the web
project now had a successful deployment of its own on this ref, at `d032283`,
the immediate parent.

That is consistent with the empty-variable reading and with the unreachable-SHA
reading alike, so it is one more observation rather than a proof. It does kill
the inference a reader would otherwise draw from the paragraph above, that this
project simply builds and the other simply skips. Neither is a property of the
project.

The practical reading, which does not depend on the hypothesis: a project whose
last successful deployment is several commits back will tend to fail open and
build, and a project that built recently will skip, so the same branch can
answer differently from one push to the next. That is the guard working in the
safe direction. It costs a build; a wrong skip costs a silent stale production.
Do not read such a build as a broken rule, do not read two projects disagreeing
as one of them being wrong, and do not read one push's outcome as a prediction
of the next.
