#!/usr/bin/env python3
"""Render a vertical 1080x1920 Short from an audio file and a title with ffmpeg.

The title goes through a text file, not the filter string, so quotes, percent
signs, colons and backslashes cannot break or alter the filter graph. The output
is measured with ffprobe before the script reports success.
"""
import argparse
import os
import subprocess
import sys
import tempfile
import textwrap

W, H = 1080, 1920
WRAP_CHARS = 20  # 64 px Sans keeps 20 characters inside 1080 px with margin


def probe_duration(path: str) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True,
    )
    try:
        return float(r.stdout.strip())
    except ValueError:
        raise SystemExit(f"Cannot read audio duration from {path}: {r.stderr.strip() or 'not an audio file'}") from None


def find_font() -> str:
    r = subprocess.run(["fc-match", "-f", "%{file}", "Sans"], capture_output=True, text=True)
    candidates = [r.stdout.strip(), "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    raise SystemExit("No usable font found. Install fonts-dejavu-core or fontconfig.")


def check_title(title: str) -> None:
    if not title.strip():
        raise SystemExit("Title is empty")
    odd = [c for c in title if ord(c) > 0x24F]
    if odd:
        print(f"Warning: {''.join(sorted(set(odd)))!r} may render as empty boxes in this font; "
              "check the frame.", file=sys.stderr)


def render(audio: str, title: str, output: str) -> None:
    if not os.path.isfile(audio):
        raise SystemExit(f"Audio file not found: {audio}")
    check_title(title)
    out_dir = os.path.dirname(os.path.abspath(output))
    if not os.path.isdir(out_dir):
        raise SystemExit(f"Output directory does not exist: {out_dir}")
    duration = probe_duration(audio)
    if duration <= 0:
        raise SystemExit("Audio has zero duration")
    font = find_font()

    with tempfile.TemporaryDirectory() as tmp:
        tfile = os.path.join(tmp, "title.txt")
        with open(tfile, "w", encoding="utf-8") as f:
            f.write("\n".join(textwrap.wrap(title, WRAP_CHARS)))
        vf = (f"drawtext=fontfile={font}:textfile={tfile}:expansion=none:fontcolor=white:"
              f"fontsize=64:line_spacing=16:x=(w-text_w)/2:y=200")
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "lavfi", "-i", f"color=c=0x0f172a:s={W}x{H}:r=30:d={duration}",
            "-i", audio, "-vf", vf, "-map", "0:v", "-map", "1:a",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
            "-movflags", "+faststart", "-shortest", output,
        ]
        print("Rendering...")
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f"ffmpeg failed:\n{r.stderr.strip()}")

    got = probe_duration(output)
    s = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height", "-of", "csv=p=0", output],
        capture_output=True, text=True,
    ).stdout.strip()
    if s != f"{W},{H}":
        raise SystemExit(f"Output is {s}, expected {W},{H}")
    if abs(got - duration) > 0.3:
        raise SystemExit(f"Output runs {got:.2f}s, audio runs {duration:.2f}s")
    print(f"Done: {output} ({got:.1f}s, {W}x{H})")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("audio")
    ap.add_argument("title")
    ap.add_argument("output")
    a = ap.parse_args()
    render(a.audio, a.title, a.output)
