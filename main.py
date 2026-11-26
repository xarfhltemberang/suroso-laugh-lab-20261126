#!/usr/bin/env python3
"""One-Liner Laugh Lab entry: the robot vacuum's excuse.

The joke is the vacuum's deadpan worldview: it never saw a sock at all,
only floor — and to a vacuum, everything on the floor is floor.
The excuse lands because it is perfectly in character: no malice,
no apology, just a machine following its job description to the letter.
"""

import os

ENTRY = "It wasn't a sock to me. It was a soft, foot-shaped piece of floor."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the line, nothing more.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
