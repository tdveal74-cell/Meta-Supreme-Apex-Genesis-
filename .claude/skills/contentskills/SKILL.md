---
name: contentskills
description: Install, drive or judge ContentSkills (blotato/contentskills, AGPL-3.0), the free skill pack that turns a coding agent into a storyboard-first video editor for faceless videos and talking-head edits. Pinned to one commit and installed outside this repository. Load before running its setup, before any narration is made with it, before anything it makes goes toward a post, or when asked to edit a talking-head take "like the Blotato video".
---

# ContentSkills

Named in Sabrina Ramonov's video "Claude Just Made Content Creation Dangerously Easy" (youtu.be/PWAWVL4h5ac, read 2026-11-30 from its transcript and description). It is a Node 22 and Python pipeline plus a localhost dashboard: the agent writes a storyboard, Tee reviews it and sends notes, the agent renders it with local FFmpeg, Chrome and Whisper. The repo is `github.com/blotato/contentskills`, pinned here to `c18c3c87e04099c1cd79c064a06a561798456e1b`, the head on 2026-11-30. Blotato, the company behind it, sells the posting connector the video ends on, and the pack steers toward it.

Licence: GNU AGPL-3.0-only (`LICENSE:1`), read from the file and not a legal opinion. Running it for our own videos carries no obligation. Copying its code into this repository, or exposing its dashboard to other people over a network with changes, would. Its example and gallery videos carry the author's likeness and voice and are outside the code licence (`THIRD_PARTY_NOTICES.md:27`). Theme art and the signature Inter font files ship without a licence statement. Tee's videos made with it are not under the AGPL (`README.md:206`).

## Install

Not run yet. A first attempt on 2026-11-30 was stopped by Tee's ruling during the video download, before any tool was installed, so nothing below has been measured here.

```bash
git clone https://github.com/blotato/contentskills.git "$HOME/contentskills"
git -C "$HOME/contentskills" checkout c18c3c87e04099c1cd79c064a06a561798456e1b
cd "$HOME/contentskills" && npm run setup
```

Prerequisites present in the cloud container on 2026-11-30: Node 22.23.5, FFmpeg 6.1.1, uv 0.11.32, Python 3.13. Setup downloads about 1.5 to 2 GB (the repo's own docs say both numbers): a Kokoro voice model, a Whisper small.en model, three Python environments, a headless Chrome fetched by an unpinned `npx --yes` and 520 example and gallery videos. Python pins have no hashes. `~` is the ephemeral container home, so the install is gone when the container is reclaimed.

Do not open Claude Code inside the checkout. Its `.claude/settings.json` registers a hook that runs `pipeline/watch.mjs` on every session start and prompt and injects review notes into the agent's context. It makes no network call, but it is repo code that feeds the agent text. Work from this repository through Bash and run the `npm run` scripts in the checkout. The repo's own `AGENTS.md` is what an agent reads for the flow; this file and this repository's `CLAUDE.md` outrank it wherever they differ.

## House rules that outrank its defaults

1. **Owned voice.** With no voice set, narration is the stock Kokoro voice `af_maple` (`pipeline/voice.py:15`). Never use it for anything that could be published. Narration comes from Tee's own clone, `TEE_CLONE` in `services/devon/show_registry.py`, made in the voice studio Tee names and brought in as finished audio. The route is `"voice": {"provider": "recorded"}` in the storyboard, which generates nothing and only checks that `projects/<name>/voice/voice.json` holds a take whose text matches each shot's narration (`pipeline/voice.mjs:17-23`). The repo expects a project script to split one take per shot and ships no such script, so that splitter has to be written and checked per project. The ElevenLabs provider in the repo posts each line to `/text-to-speech/{voice}/with-timestamps` and checks only that a voice id is present (`pipeline/voice_elevenlabs.py:62`, `:78`): if it is ever used, the id is `TEE_CLONE` and nothing else, and the audio is discarded unless the result names that id. Never use a library voice, and never create a voice clone at any vendor, without Tee's ruling on a card. The shipped example uses another person's brand voice, so it is a layout reference and never audio to reuse.
2. **Talking-head edits keep Tee's own audio.** Footage projects skip narration and keep the speaker's track (`docs/REFERENCE.md:174`). No voice replacement, dubbing or avatar code exists in the repo. The only presenter is a cartoon mushroom. Keep it that way: no face from a third party, no stock persona.
3. **Posting is closed.** The posting skills run through Blotato and have no human approval step of their own and no AI disclosure field (`skills/post-scheduler/SKILL.md:10`, `:34`). Nothing in this pack posts, schedules, sends a DM or builds a comment-to-DM automation. This session already holds a live Blotato connector, so the risk is real: no `blotato_*` write call is made on the strength of this skill. A render goes toward a post only after Tee has watched it end to end and said so on a card, then through the gated n8n lane. AI disclosure is set at publish under the platform's policy, and it is Tee's call for each piece.
4. **Dashboard.** It binds to loopback with no auth token and no CORS headers (`dashboard/serve.mjs:494`). Its "Make a new version" button spawns `claude -p` with edit rights and a Bash allowlist that includes node and python (`dashboard/serve.mjs:203`). Never expose its port, and do not press that button in a shared or cloud environment. In a cloud session there is no browser, so review the storyboard as files or screenshots.
5. **What leaves the machine.** By default nothing, apart from the setup downloads. The `/generate` skill sends prompts and reference images to kie.ai, with fal.ai and WaveSpeed as fallbacks (`skills/generate/SKILL.md:33`), and hosts reference images on Blotato's upload service even when not publishing (`skills/generate/models/seedance-1-0-pro-image-to-video.md:41`). Never hand it a reference image of Tee's face, or any face, without a ruling. `style from <url>` can borrow the browser's login cookies through yt-dlp (`pipeline/style.mjs:62`): never allow that. Keys never go into chat. In this environment the proxy already injects real credentials for `generativelanguage.googleapis.com` and `api.wavespeed.ai`, so a placeholder key in its `.env` could switch on billed calls.
6. **No paid call without Tee's yes on a card.** ElevenLabs narration, `/generate` and any other metered tool each go to Tee on an `AskUserQuestion` card naming the tool and the price. Time gate: a render still running after 30 minutes is stopped and reported, and after three failed renders of the same piece the session stops and asks.
7. **Provenance.** With every render, hand Tee the voice id, each model and tool used, each asset with its licence, and any reference video. Reference videos are for structure and pacing only, never their footage, audio or likeness.

## What the review verified

A read-only review of the pinned commit on 2026-11-30: six scanners over setup, network, voice, posting, licence and fit, then one independent verifier per finding. 74 agents ran, 4 findings were refuted and dropped, and the rest were confirmed against the files. Nothing in the pack was executed. The review found no malware, no telemetry and no outbound call in the dashboard's pages. It graded most findings as notes. The ones it graded important: ElevenLabs sends every narration line off the machine, the posting paths have no AI disclosure, and AGENTS.md says Git LFS is not needed while theme art stays as pointer files.

Its other findings: no tests and no CI for the product, only an upstream workflow that lets an AI reviewer merge its own pull requests; shader transitions need OpenGL 3.3, which a container without a GPU may not give; Windows and macOS paths are hardcoded in places; two docs name files that do not exist (a posting hand-off and a warmup playbook).

Not verified: `npm run setup` end to end, any render, the dashboard running, the splitter for recorded narration, how the stock `af_maple` voice and the clone compare once Tee's audio is in, and any machine other than a Linux cloud container.

## Moving the pin

Change the commit in this file and in the install block together, re-read the rules above against the new code, and run the install again in a fresh directory. An unchanged `.claude/settings.json` hook is the first thing to compare.
