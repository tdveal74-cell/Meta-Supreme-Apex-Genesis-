# Presence service /health and LiveKit

Moved verbatim from SKILL.md. Read before making any claim about the presence service wiring or audio.

**The presence service reads itself back, which the other four cannot.**
`GET /health` is unauthenticated and returns the eleven keys pinned by
`test_presence_service.py::test_health_says_only_these_things_and_no_more`:
`inference` and `fallback` name the live providers, `speech` says whether the
Cartesia clone or the mock is wired, `livekit_configured` is the deployed
variable set rather than the repo default, `cors_origins` is the list whose being
wrong makes the chat's `POST /tts` fail silently with a discarded 200, and
`breaker` carries the live circuit state. So for this one surface the honest
answer to "what is production serving" comes from the service itself rather than
from a deployment record, and a claim about its wiring that was not read off
`/health` is unverified.

That count said nine until 2026-09-17, when a read-back counted the set in the
test instead of trusting the sentence. Protocol v2 added `ears` and
`protocols`, and `protocols` is the one worth reading on a stale estate: a
client that cannot speak v2 and a service that can look identical from the
service's side, which is how the push to talk lane was live on presence and
unserved by the web surface for 18 hours. **Count them from the test.** The key set is pinned deliberately: a field added there
is published to anybody, so it is a decision and not a debugging leftover.

**AND A CONTAINER CAN NOW READ IT. Tee opened it on 2026-09-16.** For most of
that day it could not: the network policy blocked `*.up.railway.app`, `curl`
got `CONNECT tunnel failed, response 403` from the agent proxy, and the one
surface that can prove its own wiring was the one surface no session could
prove. Tee added `*.up.railway.app` under Custom allowed domains in the Claude
Code environment settings, which is the same remedy the two n8n hosts needed
and for the same reason: a key alone was never enough.

Proven by the read itself, not by the setting being saved:

```
curl https://presence-production-d272.up.railway.app/health   200, the pinned keys
curl https://api-production-5644.up.railway.app/api/v1/health 200, healthy
```

The wildcard covers both hosts and any Railway service added later. **So read
`/health` rather than saying unverified.** The four fields nothing else could
reach came back `speech: cartesia`, `livekit_configured: false`,
`cors_origins` naming five origins, and `breaker` closed with zero breaches.
**`livekit_configured: false` is not merely expected, it is the state in which
DEVON can speak at all, and it is worth understanding before anybody touches
those variables.** This paragraph said the value was "pinned by
`test_presence_service.py:106`". That test builds the app from the TEST
environment, where the `LIVEKIT_*` variables are unset, so it pins the local
value and says nothing whatever about production. The real reason lives in
`apps/presence/main.py`, where `audio_over_websocket` is `not
livekit_configured`.

**It fired on 2026-09-16 at 11:13:58Z, hours after being written up as a
hazard.** The three `LIVEKIT_*` variables were set on the Railway `presence`
service. Railway redeployed, `/health` went `livekit_configured: true` with
`audio_over_websocket: false`, and the build then running produced every audio
frame and dropped it. `/health` still answered 200, the socket still opened,
the page still rendered, the breaker still read closed with zero breaches, and
DEVON said nothing. Nothing logged an error, because from that build's point of
view nothing had gone wrong. Tee removed the three variables and `/health` read
`false, true` again by 11:42:16Z.

So when reading this surface back: **a healthy looking `/health` is not proof
that audio works.** The pair to read is `livekit_configured` and
`audio_over_websocket` together, and `true, false` means silence unless the
deployed build carries `apps/presence/livekit_publisher.py`. Check which
commit the service is actually running before concluding anything, because the
variables and the code that honours them move independently.

**Closed on 2026-09-16 at 13:27:51Z.** The publisher merged in PR #250, Railway
deployed it on `f459ba0`, Tee set the three variables and heard DEVON speak from
the presence stage. That is the first audio this estate has put into a real
LiveKit room. It also flips the reading above: on a build carrying
`apps/presence/livekit_publisher.py`, `true, false` is the WORKING state rather
than the silent one, so the pair alone no longer tells you which it is and the
serving commit is the thing to check. The log for that turn carries the socket
accept and `POST /livekit/token` at 200.

Two traps from that same hour, both cheap and both paid for. A `/health` read
taken inside a deployment cutover is answered by the OUTGOING container: a read
at 13:18:47Z said `livekit_configured: false` while the incoming container,
started at 13:18:46Z, did not finish booting until 13:18:49Z and had the values
all along. That reading was reported as a clean boot of the new build and was
not one. Wait for the deployment to report SUCCESS, then read, and check the
container start time in the logs against the timestamp of your own request. And
`list-variables` returns names only for an OAuth credential, so a variable
NAME on a service says nothing about whether it holds a value; read the
behaviour instead.

One more shape worth knowing: the variables were first set on the **api**
service rather than presence, where they are completely inert. Nothing under
`app/`, `services/` or `deploy/` reads `LIVEKIT_*`; only `apps/presence/` does.
An estate can therefore look configured for LiveKit while the service that
needs it has nothing.

A denial is still a denial: if this ever answers 403 again, say so with the
reason rather than retrying it, and check whether the environment changed.

**Count the Vercel projects before trusting any of this.** On 2026-08-27 a
diagnosis assumed two and there were four, all deploying from this one
repository: `meta-supreme-web` (since retired) and `devon-soul` above, plus
`meta-supreme-apex-genesis` and `meta-supreme-apex-genesis-web`, both imported
on 2026-08-26. The third had no `ignoreCommand` and rebuilt on every push to
every branch, which is what actually exhausted the cap; it was paused on Tee's
instruction. `list_projects` is the only honest answer to "how many are there",
and the Vercel commit statuses on a PR head name every project that ran, which
is how the extra two were found.

Identifiers live in the estate's own records rather than here, because a stale
id in a skill file is worse than no id. Read them from
`docs/devon/SYS_SPEC_devon-ecosystem_v1_2026-08-26.md` under "Deployment, read
back", or from the project list, and confirm they still resolve.
