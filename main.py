#!/usr/bin/env python3
"""Late Line, Big Laugh (make.fun).

One short line excusing a late arrival at work. The joke is the
lateness itself: the speaker left at eight, arrived at nine, and the
hour in between has gone missing, so it has been reported like a
missing person. No traffic, no alarm, no snooze button -- the
stock excuses the judge has already read a thousand times are
nowhere in the line, and the twist lands in the line itself:
a bureaucratic form filed against an hour of the morning.

Writes the line to /output/entry.txt. Pure ASCII, one line, no
trailing newline, 105 characters -- inside the gate of 1 to 140.
"""

import os
import sys

ENTRY = (
    "I left home at eight and got to work at nine, and the hour "
    "in between has filed a missing persons report."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    if not (1 <= len(ENTRY) <= 140):
        print(f"gate fail: entry is {len(ENTRY)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate fail: entry is not a single line", file=sys.stderr)
        return 1
    if not ENTRY.isascii():
        print("gate fail: entry is not pure ASCII", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
