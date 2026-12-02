# link-to-short installed as a separate one month test

Status record for the `claude/new-session-hq1k6x` branch. Supersedes nothing. The skill
arrived on 2026-12-02 as a tarball from Tee's other session. It turns one pasted URL into a
vertical test Short with free tools. It was audited the same day, then installed on Tee's
ruling.

## What it is and what it is not

A scrape, script, voice and render pipeline using trafilatura, edge-tts and ffmpeg, under
`.claude/skills/link-to-short/`. Manual only (`disable-model-invocation`). Its voice is a stock
Microsoft voice and its picture has no face, so it breaks the owned voice rule and the 2026-10-31
face-on ruling for TQO and NCO Forge Shorts. That is why Tee kept it off every brand.

## The ruling

Asked on a card what to do with it, Tee answered: "Keep this separate from my brands right now.
If the shorts do then then I'll incorporate. But test it for a month then revisit. So install it."
The skill says so in its own scope section. Revisit on or after 2027-01-02, with the Shorts'
numbers.

## The audit

Four finders (house rules, executed scripts, spec and evals, external policy) returned 55
findings. A separate verifier re-checked each one: 52 confirmed, 1 left unverified, 2 refuted,
and 13 confirmed findings were cut to a lower severity. 60 agents ran. The result file is in the
session's task output and is not committed.

Confirmed and kept as the reason for the scope: stock voice with no owned path, no face, no
human review step, no disclosure step, and a pipeline that narrates scraped third party pages
(YouTube reused content and inauthentic content rules). Edge-tts is an unofficial client of a
Microsoft service with no stated commercial terms. The cloning note named XTTS and Coqui, whose
model licence bars revenue use.

Confirmed script defects, all measured by running the scripts: render.py crashed on any
apostrophe, blanked the title on a percent sign, ate backslashes, did not wrap long titles and
clipped them off the frame. speak.py treated literal text ending in .txt as a path and left a
zero byte mp3 on failure. scrape.py had no output cap and treated `--help` as a URL.

## What changed

- render.py writes the title to a text file with expansion off, wraps it, finds a font through
  fontconfig and measures the output with ffprobe (1080x1920, duration within 0.3 s of the audio).
- speak.py takes a file only if it exists, refuses empty text, removes a partial mp3 and has
  `--help`.
- scrape.py accepts http and https only, caps output at 12000 characters, exits 2 on a page under
  400 characters and has `--help`.
- SKILL.md gained the scope note, a rights check, a source fidelity check (every number and name
  must appear in the scraped text), a human review gate and a disclosure step. The "humanize"
  step is now "tighten for speech".
- evals.json lists runnable commands with expected exit codes. triggers.json has near miss
  negatives.
- CLAUDE.md now says twenty-seven skills, twenty ours, six manual only, and `link-to-short` is
  named. SKILLS_PROVENANCE.md has an entry.

## Measured after the fixes

Run on 2026-12-02 with ffmpeg 6.1.1 and trafilatura in a throwaway venv. Titles "Plain title",
"It's 100% real: a, b; c [d]", a backslash title and a 100 character title all rendered 1080x1920
at 3.0 s from a 3.0 s tone. An empty title exits 1. A title crafted to break out of the drawtext
value (`x':textfile='/etc/hostname`) renders as that literal text, and a frame read back shows no
file content. A missing audio file exits 1 with a clean message. Scrape: a live fetch of
example.com exits 2 (156 characters), an 80 character fixture exits 2, a 44157 character fixture
prints 12001 bytes with a truncation note, and a file:// URL exits 1. speak.py: a missing .txt
path and empty text each exit 1 and leave no mp3.

## Not measured

- A real edge-tts synthesis. The sandbox's TLS interception blocks the Microsoft endpoint, so the
  voice stage and the real spoken length of a 110 to 150 word script are unmeasured.
- A fetch of a real article. The 44157 character cap test used a fixture with the fetch call
  replaced, because trafilatura 2.4.0 refuses loopback addresses by default.
- Which YouTube channel the test Shorts go on. Tee has not named one, so nothing is uploaded.
- Whether a human watched a full render end to end. None has been produced from a real article.

## DEVON RECEIPT

```text
AREA: Systems
TYPE: SYS_OPS
ARTIFACT: link-to-short installed as a separate one month test
DATE: 2026-12-02
DECISIONS: install link-to-short under .claude/skills as a manual only utility, kept separate from every brand, tested for one month and revisited on or after 2027-01-02, with the Shorts' numbers (Tee, 2026-12-02); it never publishes under a show's name, face or voice and uploads only to a test channel Tee names
FINDINGS: audit of 55 findings, 52 confirmed by separate verifiers, 1 unverified, 2 refuted; stock edge-tts voice, no face, no review or disclosure step and narration of scraped pages were the scope reasons; render.py crashed on apostrophes, blanked titles on percent signs and clipped long titles, all fixed and re-measured; a title built to inject a textfile into the drawtext filter renders as plain text; real edge-tts synthesis blocked by the sandbox and unmeasured
OPEN: Tee names the test channel; a human watches the first real render end to end; revisit on or after 2027-01-02 with numbers; whether the format earns an owned voice and face rebuild is his ruling then
STATUS: built, tested locally, put through a four lens audit with a verifier per finding; pull request opened as a draft, not merged
TOKEN: dcp_claude_f18d1fd0d3e6a354456d28bfbbe62973b702de8f
```
