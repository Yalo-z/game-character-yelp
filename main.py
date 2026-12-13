#!/usr/bin/env python3
"""One-star review, filed by the character who lived it.

Ninety-nine elixirs stayed corked for a boss that never showed.
A tutorial slime collected the kill instead, the player quit,
and the character is still out in the rain with the save file.
"""

import os

LINE = (
    "★☆☆☆☆ He hoarded 99 elixirs for a boss he never reached, "
    "died to a tutorial slime, rage-quit, and left me standing "
    "in the rain holding his save file."
)
LIMIT = 199


def check(line):
    assert line == line.strip(), "padding"
    assert "\n" not in line and "\t" not in line, "must stay one line"
    assert "  " not in line, "double space"
    assert len(line) <= LIMIT, "over the character limit"
    assert line.startswith("★"), "rating opens the review"
    assert "elixirs" in line and "slime" in line, "habit must be concrete"
    assert "rage-quit" in line, "the exit is part of the review"
    return line


def emit(line):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    emit(check(LINE))
    print(LINE)
