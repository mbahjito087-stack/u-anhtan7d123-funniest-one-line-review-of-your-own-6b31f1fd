#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026.

Writes a single one-line, film-critic-style review of my own 2026 to
/output/entry.txt (falling back to ./entry.txt) and prints it.
Python standard library only.
"""

import os
import sys

# One sentence, film-critic voice: a tense financial thriller about
# checking the balance before every coffee, where the balance always
# drops by exactly the price of one coffee.
REVIEW = (
    "A white-knuckle financial thriller: in 2026 I checked my balance "
    "before every coffee, and the shocking twist, every single time, "
    "was that it had dropped by exactly one coffee."
)


def validate(line: str) -> str:
    """Validate the review line; raise ValueError if it breaks the rules."""
    if not isinstance(line, str):
        raise ValueError("review must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if line != line.strip():
        raise ValueError("review must not have leading/trailing whitespace")
    # Length is measured in UTF-8 characters.
    length = len(line.encode("utf-8").decode("utf-8"))
    if not 1 <= length <= 200:
        raise ValueError(f"review must be 1-200 characters, got {length}")
    if not line.endswith("."):
        raise ValueError("review must be one sentence ending with a period")
    if line.count(".") != 1:
        raise ValueError("review must be a single sentence (one period)")
    return line


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./entry.txt.

    Returns the path actually written.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return path
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        return path


def main() -> int:
    line = validate(REVIEW)
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
