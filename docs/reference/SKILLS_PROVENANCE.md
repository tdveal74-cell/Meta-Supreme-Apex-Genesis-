# Skills: descriptions and vendored provenance

This file was moved out of CLAUDE.md on 2026-12-01 so that CLAUDE.md stays small enough to load whole into every session.
CLAUDE.md holds the standing rule; the text below is kept verbatim as history and detail.

## Skills in this repository

`.claude/skills/` carries twenty-five. Eighteen are ours: `steward` (CI and PR
conventions, load it for anything touching either), `deploy-readback` (what the
production surfaces are actually serving), `estate-reconcile` (checking records
against the live estate), `devon-learning-lane` (the Build 12 learning lane and
the n8n house conventions), `devon-grill` (interviewing Tee for the context no
file holds, filed as `docs/devon/CAPTURE_*`), `shadow-we-share-brand` (the
podcast's brand system, its flagship standard, palette, mark and voice),
`startup-reverse-engineering` (turning a named startup into one business to
build: the steal, the wedge and a verdict, with every figure sourced or marked
unverified), `paste-loop` (handing Tee one command or Colab cell for his own
device and judging the output he pastes back: one step, the exact success line,
a pass or fail verdict first), `tsws-repair-workflows` (running and judging the
three TSWS editable repair methods and their synthetic tests, with the twenty
defects the 2026-10-13 gauntlet found and the test that now guards each one),
`tsws-shot-prompt` (writing, running and judging a TSWS generation prompt on
WaveSpeed or its Cinema Studio from the live canon on Drive: end frame first, a
head sheet for the start frame, and the alignment checks measured on SH020 on
2026-10-30), `tqo-viral-output` (drafting Quiet Operator Shorts and long-form
episodes to the working hook patterns of the niche, inside the live episode
canon, with no invented metric), `nco-forge-viral-output` (the same for NCO
Forge, with the stolen valor, benefits and combat footage lines from its canon
branch), `acx-viral-output` (the same for Ascension Caudex awakening content,
with physics words held as metaphor and no health, fear or conspiracy claims),
`genjutsu-open-workflow` (installing or judging the Genjutsu persona-swap app,
what it sends off the machine, and the three changes required before any key
goes in), `watch-long` (long-form video evidence from a cloud session:
ten minute windows read by Gemini, then one synthesis, because the relay in
front of the container cuts a request at its 30 second first byte and a cold
whole video of twenty minutes or more does not make it; measured 2026-10-28
and written into its SKILL.md), `openmontage` (installing and driving
calesthio/OpenMontage, an AGPL-3.0 agent-driven video production system, from
a pinned commit outside this repository by its own installer, with the owned
voice, spend and publishing rules its defaults would break; installed and a
zero-key demo rendered 2026-10-30, then put through a gauntlet review and
hardened 2026-10-31; its installer's guards are tested offline in
`test_openmontage_installer.py`), `contentskills` (Blotato's free ContentSkills
pack, pinned to `c18c3c8` and installed outside this repository, held to Tee's
owned voice and a closed posting door; reviewed read-only 2026-11-30 and not yet
installed or rendered), and `mpt-shorts` (MoneyPrinterTurbo held to
one flow: our own script, Tee-clone voiceover and local clips assembled into
one vertical Short through `tools/mpt_shorts/render_short.py`, which refuses
the keyword-to-video template YouTube will not monetize; audited and rendered
in a sandbox on 2026-10-31, then ruled out for TQO and NCO Forge Shorts the
same day because it cannot carry Tee's face; the face-on Shorts format is
`docs/devon/TQO_CANON_face-on-shorts-format_v1_2026-10-31.md`). None of those three is vendored: no upstream file
is copied in, so none carries an `UPSTREAM.md`, and each one's provenance lives in its
SKILL.md.

Added 2026-12-01: `bg-handoff` (hands a heavy session to a fresh background agent through
a redacted handoff file and `claude --bg`; manual only, ours, not vendored). That makes
twenty-six skills, nineteen ours, five manual only. CLAUDE.md carries the live count.

Added 2026-12-02: `link-to-short` (one pasted URL to a vertical test Short with trafilatura,
edge-tts and ffmpeg; arrived as a tarball from Tee's other session, audited the same day, then
installed on his ruling as a one month test kept separate from every brand; manual only, ours, not
vendored; revisit on or after 2027-01-02). That makes twenty-seven skills, twenty ours, six manual
only.

This paragraph said six and five until 2026-09-12, when a session counted the
directory instead of the sentence. `shadow-we-share-brand` had been committed
since `962f104` and was named nowhere. Do not edit these two numbers by hand:
`test_estate_reconcile.py::test_the_skill_inventory_is_counted_from_the_directory`
reads the directory and fails when they drift, which is the only reason this
line can now be trusted.

The eleventh, `scroll-craft`, is vendored third-party work: Nate Herk's
scroll-driven landing page skill, MIT, copied from `nateherkai/scroll-craft`.
Never edit it in place, fixes go upstream, and `test_vendored_skills.py`
enforces that against `MANIFEST.sha256` rather than trusting the prose. Read
`.claude/skills/scroll-craft/UPSTREAM.md` before syncing it, which also means
regenerating that manifest, and before adding `nateherk-design` to the pinned
marketplace, which would double load the same skill name. Its scripts want
Node 18+, a full ffmpeg, and `playwright-core` plus Chrome;
`node .claude/skills/scroll-craft/scripts/doctor.mjs` says which are present.
None of them are pinned or installed by this repository.

The twelfth, `hypit`, is vendored too: Hypit.AI's video direction and
production skill, copied from `hypit-ai/hypit` on 2026-10-16. Same rules and
the same test, one manifest per skill. Its licence is NOT MIT: it is Apache 2.0
plus conditions, free for our own work and our own output, and a commercial
licence is needed before it runs as a hosted service for other parties or ships
inside anything sold. `.claude/skills/hypit/UPSTREAM.md` carries the full
reading. The folder runs nothing itself, but following it means installing the
`@hypit/hypit` runtime and connecting paid model providers, and both of those
are Tee's to approve. Do not also install it with `npx skills add -g`, which
would load a second copy under the same name.

The thirteenth, `typesafe-ai`, is vendored too: TypeSafe AI's skill for
building with its System One models, Jev among them, copied from
`typesafe-ai/skills` at `65a39f3` on 2026-10-16. MIT, one Markdown file, runs
nothing. Same rules and the same test. Tee asked for it installed and used on
this project, and the plugin install lands in the ephemeral `$HOME`, so this
copy is what loads. Do not also install `typesafe@typesafe-ai`, which carries
the same skill. Its first rule is to read `docs.typesafe.ai`. The cloud network
policy refused that host early on 2026-10-16 and answered it later the same
day, after Tee updated the environment; `.claude/skills/typesafe-ai/UPSTREAM.md`
records both reads and what was checked on each.

The fourteenth, `watch`, is vendored too: Bradley Bonanno's `/watch` skill,
which turns a video URL or local file into timestamped frames and a transcript
for the agent to read, or hands the whole video to Gemini when a
`GEMINI_API_KEY` is set. Copied from `bradautomates/claude-video` at `03ceb42`
(release 0.3.2) on 2026-10-28, after Tee sent a screen recording of a YouTube
Short that named it. MIT. Same rules and the same test. Unlike the other three
it ships ten Python scripts that run `ffmpeg` and `yt-dlp` and, by the user's
choice at setup, send video to Google, audio to Groq or OpenAI, or install a
1.5 GB WhisperX environment. None of that runs until the skill is invoked and
the setup wizard is answered. Its scripts fail 23 house lint rules, so
`ruff.toml` excludes that one directory rather than editing upstream code.
`yt-dlp` and Deno are not in the cloud image, `ffmpeg` is; the scripts were
read in full and not executed here. The API key, if Tee wants the Gemini
engine, is his to set, and in a cloud session `~/.config/watch/.env` lives in
the ephemeral `$HOME`, so it does not persist between tasks. The skill's own
wizard offers to take the key pasted in chat; never take that route here,
because the gate ledger reads every transcript. Do not also add
`bradautomates/claude-video` as a plugin marketplace in a session that has
this checkout; its `SessionStart` hook was deliberately not vendored.
`.claude/skills/watch/UPSTREAM.md` carries the full reading.

Three more are vendored too, from Tee rather than from GitHub: `effectcraft`,
`filmcraft` and `photocraft`, three of the thirteen ArtCraft skills installed
on his VPS, ruled on a card on 2026-10-31, "Vendor the three that touch this
work", each "with a manifest and UPSTREAM.md, a separate PR". Each is a
`SKILL.md`, an `evidence.md` claim table and a three line `agents/openai.yaml`,
and filmcraft adds two `references/` files. They were written for Tee on
2026-10-18 against the storytold clean room Rust reimplementations of After
Effects (`storytold/effectcraft` v0.11.1), Premiere Pro (`storytold/filmcraft`
v0.9.0) and Photoshop (`storytold/photocraft` v0.10.0), all three alpha by
their own parity tables, all three MIT OR Apache-2.0, read from the
repositories at the documented commits rather than from the skill text, since
the filmcraft one never says. They came as `ArtCraft_Skills_for_Claude.zip`,
sha256 `39ce1650184662d1c4c4db5168e4d7e660b971a7390b369379e665445bb29f60`,
and every file was checked against the zip's own `MANIFEST.json` before it
was copied, eleven of eleven. Same rules and the same test, with one
difference the test now carries: the copy had no licence file, because the
skills are Tee's and not a third party's, so none is written for them here and
`test_vendored_skills.py` pins its absence. Fixes go to the source copy on the
VPS and come back as a new zip; a file edited under `.claude/skills/` fails
the manifest. The apps are in neither this repository nor the cloud image. The
zip's README says they live under `/opt/artcraft` on `srv1936199`, which is
unverified from a cloud session, while the skills' own launch lines are
written for macOS `.app` bundles, so read the VPS before running one. The
EffectCraft and FilmCraft control channels carry no authentication; the
PhotoCraft one takes a token, which is a credential and never goes into chat.
Each `UPSTREAM.md` carries the full reading.
