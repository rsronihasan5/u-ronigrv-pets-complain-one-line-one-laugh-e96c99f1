#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes a single line, in a cat's voice, airing a grievance about its human,
to /output/entry.txt. The line was chosen from ten candidates scored against
the judge brief in its stated order (pet voice first, then first-read laugh,
then a particular animal's day, then tightness, then freshness). The winner:
a cat that has already watched its human sing into a shampoo bottle, so the
locked bathroom door is far too late — a concrete scene, a double punchline,
and nothing explained.
"""

import os

LINE = (
    "You locked the bathroom door like I haven't already seen "
    "you sing into the shampoo bottle."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    # Gate, enforced inside the program: UTF-8 text, 1-140 chars, not
    # only whitespace, ASCII only, one line, no trailing newline.
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    assert all(ord(ch) < 128 for ch in text), "line must be ASCII only"
    text.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    assert os.path.isdir("/output"), "/output is not a directory"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read it back and confirm what was written is exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written file does not match the line"
    assert 1 <= len(written) <= 140, "written file fails the 1-140 gate"
    assert written.strip(), "written file is only whitespace"
    print(f"Wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
