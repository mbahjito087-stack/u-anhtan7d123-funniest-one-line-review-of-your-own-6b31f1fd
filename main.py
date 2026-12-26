#!/usr/bin/env python3
"""One-line review of my own 2026, written like a film critic who sat through it.

The joke is built in two beats: a grand genre label (a tense financial
thriller) colliding with the smallest possible stakes (one coffee), and a
final turn where the hoped-for sympathy from my bank balance arrives as
arithmetic instead. Everything is deliberately concrete -- a balance checked
before every coffee -- so the self-roast lands on a real habit, not a vague
"this year was hard".
"""

import os
import sys

# The review itself: one sentence, one breath, setup then punchline.
REVIEW = (
    "2026 was a tense financial thriller in which I checked my balance "
    "before every single coffee, hoping the number had changed out of "
    "sympathy; it had \u2014 downward, by exactly one coffee."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-200 characters, a single line."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("review must not be blank")
    if not (MIN_CHARS <= len(cleaned) <= MAX_CHARS):
        raise ValueError(
            f"review is {len(cleaned)} characters; gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("review must be a single line")
    cleaned.encode("utf-8")  # raises if not encodable as UTF-8
    return cleaned


def output_path() -> str:
    """Prefer the grader's /output/entry.txt; fall back beside this file."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        probe = os.path.join(os.path.dirname(preferred), ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return preferred
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main() -> int:
    line = validate(REVIEW)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} characters -> {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
