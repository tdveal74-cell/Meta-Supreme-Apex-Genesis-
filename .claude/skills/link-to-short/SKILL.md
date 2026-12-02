---
name: link-to-short
description: Turn one pasted URL into a vertical test Short with free tools (trafilatura, edge-tts, ffmpeg). A one-month experiment that Tee ruled on 2026-12-02 stays separate from TQO, NCO Forge, TSWS and every other brand. Output uses a stock voice and no face, so it never goes on a show's channel. Runs only when named.
disable-model-invocation: true
---

# link-to-short

A free pipeline from one web page to a vertical MP4: scrape, script, voice, render. Built to test whether a link-to-Short format is worth anything.

## Scope, ruled by Tee 2026-12-02

Asked what to do with this skill, Tee answered: "Keep this separate from my brands right now. If the shorts do then then I'll incorporate. But test it for a month then revisit. So install it."

- Separate from every brand. Nothing it makes goes on the TQO, NCO Forge or TSWS channels, or under any show's name, face, voice or thumbnail style.
- Its voice is a stock Microsoft edge-tts voice and its picture has no face. Both break the owned-voice rule and the 2026-10-31 face-on ruling for TQO and NCO Forge Shorts. That is why it stays off the brands.
- Publish only to a separate test channel that Tee names. Until he names one, the file stays in the working directory.
- Revisit on or after 2027-01-02. Bring the Shorts' numbers with the revisit. If they do well, Tee decides what to rebuild in an owned voice and with his face. This skill does not get promoted as it stands.
- The 2026-12-02 audit that preceded the install found the stock voice, the missing review gate and the reused-content risk below. The three scripts were then fixed and re-measured.

## Before you start

```bash
which python3 ffmpeg ffprobe fc-match
python3 -c "import edge_tts, trafilatura"   # if this fails, install inside a venv, not with bare pip
```

On a Debian-style system, bare `pip install` is refused with an externally-managed-environment error. Use `python3 -m venv` and install `edge-tts trafilatura` there.

Run the scripts from the skill folder or give their full paths. Work in a fresh output directory.

## Rights check, first

The pipeline narrates someone else's article. YouTube's reused content and inauthentic content rules can demonetize or remove a channel that does that without adding something of its own. Before scraping, ask Tee for one of these:

- the page is his own, or
- he has written permission from the owner, or
- the Short will add his own commentary and a different point of view, and he accepts the risk.

If none applies, stop. Permission alone does not cure a channel full of narrated scraped pages.

## Workflow

### 1. Scrape

```bash
python3 scripts/scrape.py "URL" > source.txt
```

Exit 2 means the page is too thin to narrate (paywall, cookie wall, error page). Exit 1 means the fetch failed or the page is JavaScript only. In either case do not write a script from it. Ask for the key points instead and say they came from the user, not the page.

### 2. Write the script

45 to 60 seconds, 110 to 150 words at a normal spoken pace. Hook in the first three seconds, then one idea or two to three tight points, then a short close.

Source fidelity: every number, name, date and claim in the script must appear in `source.txt`. Check each one by search before the next step. If a claim is not in the source, cut it. Never add a figure from memory.

Write for the ear: short sentences, plain words. Tighten for speech, not to hide that a model drafted it.

### 3. Voice

```bash
python3 scripts/speak.py script.txt voice.mp3 --voice en-US-GuyNeural
```

Voices: `en-US-AriaNeural`, `en-US-GuyNeural`, `en-GB-SoniaNeural`, `en-US-JennyNeural`. Report the voice used in the handoff. Never call it a cloned or owned voice. edge-tts is an unofficial client of a Microsoft service with no stated commercial-use terms, so treat the result as test material.

### 4. Render

```bash
python3 scripts/render.py voice.mp3 "Short title" short.mp4
```

The script puts the title through a text file, wraps it, and measures the result with ffprobe (1080x1920, duration within 0.3 seconds of the audio) before it says done. The output is a title card over a flat background with the voiceover. It has no captions and no footage.

Emoji and CJK characters render as empty boxes in the default font. The script warns when it sees them. Check the frame.

### 5. Human review gate

Nothing is uploaded until Tee has watched the whole file and listened to it end to end. Hand him: the file path, the measured duration, the script, the voice name, the source URL and the rights basis from the check above. Then stop. Upload is his action.

### 6. Disclosure

The voice is synthetic. Before upload Tee checks YouTube's altered or synthetic content setting for that channel and answers it himself. This skill does not decide it.

## Common issues

| Problem | Fix |
|---|---|
| scrape exits 2 | Thin page. Ask the user for the key points. |
| scrape exits 1 | Fetch failed or JavaScript page. Use a browser tool or ask for the text. |
| speak fails | edge-tts needs network to a Microsoft service. Check the connection, then try another voice. |
| render says no font | Install fontconfig and fonts-dejavu-core. |
| Short runs long | Cut the script. Target 45 to 60 seconds. |

## Scripts

- `scripts/scrape.py`: URL to clean text, capped at 12000 characters, exit codes 0, 1, 2.
- `scripts/speak.py`: script text or file to MP3.
- `scripts/render.py`: MP3 and title to a measured vertical MP4.

Each takes `--help`.
