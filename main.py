#!/usr/bin/env python3
"""Game character Yelp review entry: emits a single rated line.

The character reviews the player: the elixirs were saved for a boss
that never came, the tutorial slime did the damage, and the rage-quit
left the character holding the save file. Output goes to entry.txt
under MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

REVIEW = (
    "★☆☆☆☆ He hoarded 99 elixirs for a boss he never reached, "
    "died to a tutorial slime, rage-quit, and left me standing "
    "in the rain holding his save file."
)
MAX_CHARS = 199


def validate(text):
    """Reject anything that is not one tidy, unpadded line."""
    problems = []
    if not text or not text.strip():
        problems.append("empty")
    if len(text) > MAX_CHARS:
        problems.append("too long")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("not one line")
    if "  " in text:
        problems.append("double space")
    if text != text.strip():
        problems.append("padded")
    if not text.startswith("★"):
        problems.append("must open with star rating")
    if problems:
        raise ValueError("invalid entry: " + ", ".join(problems))
    return text


def destination():
    """Where the harness expects the entry file to land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    line = validate(REVIEW)
    destination().write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
