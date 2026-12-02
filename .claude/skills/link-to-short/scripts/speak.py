#!/usr/bin/env python3
"""Turn script text into an MP3 with edge-tts.

edge-tts is an unofficial client of a Microsoft service and its voices are stock
voices. Output from this script is for the separate test channel only, never for
a show's channel.
"""
import argparse
import asyncio
import os
import sys

DEFAULT_VOICE = "en-US-AriaNeural"


async def speak(text: str, output: str, voice: str) -> None:
    import edge_tts  # imported late so --help works without it

    existed = os.path.exists(output)  # only ever remove a file this run made
    try:
        await edge_tts.Communicate(text, voice).save(output)
    except Exception:
        if not existed and os.path.exists(output):
            os.remove(output)  # never leave a 0-byte mp3 that looks like a result
        raise
    if os.path.getsize(output) == 0:
        if not existed:
            os.remove(output)
        raise RuntimeError("edge-tts returned no audio")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("source", help="path to an existing script file, or the literal text")
    ap.add_argument("output", help="output .mp3 path")
    ap.add_argument("--voice", default=DEFAULT_VOICE, help="edge-tts voice name")
    args = ap.parse_args()

    if os.path.isfile(args.source):
        with open(args.source, "r", encoding="utf-8") as f:
            text = f.read().strip()
    elif args.source.lower().endswith(".txt"):
        print(f"No such file: {args.source}", file=sys.stderr)
        return 1
    else:
        text = args.source.strip()
    if not text:
        print("Script text is empty", file=sys.stderr)
        return 1

    try:
        asyncio.run(speak(text, args.output, args.voice))
    except Exception as exc:
        print(f"edge-tts failed: {exc}", file=sys.stderr)
        return 1
    print(f"Saved: {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
