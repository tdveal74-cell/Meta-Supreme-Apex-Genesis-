#!/usr/bin/env python3
"""Fetch one http(s) page and print its clean text, capped, with honest exit codes.

Exit 0: text printed. Exit 1: fetch failed or nothing extractable.
Exit 2: the page is too thin to narrate (paywall, cookie wall, error page).
"""
import argparse
import sys
from urllib.parse import urlparse

MIN_CHARS = 400


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("url", help="http or https URL")
    ap.add_argument("--max-chars", type=int, default=12000, help="cap on printed text (default 12000)")
    args = ap.parse_args()

    if urlparse(args.url).scheme not in ("http", "https"):
        print("Only http and https URLs are accepted", file=sys.stderr)
        return 1

    import trafilatura  # imported late so --help works without it

    downloaded = trafilatura.fetch_url(args.url)
    if not downloaded:
        print("Failed to fetch URL", file=sys.stderr)
        return 1
    text = trafilatura.extract(
        downloaded, include_comments=False, include_tables=False, favor_precision=True
    )
    if not text:
        print("No extractable text found (JS-only page?)", file=sys.stderr)
        return 1
    if len(text) < MIN_CHARS:
        print(
            f"Only {len(text)} characters extracted. Treat as a paywall, cookie wall or "
            "error page. Do not narrate it; ask for the key points instead.",
            file=sys.stderr,
        )
        return 2
    if len(text) > args.max_chars:
        print(f"[truncated from {len(text)} to {args.max_chars} characters]", file=sys.stderr)
        text = text[: args.max_chars]
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
