#!/usr/bin/env python3
"""Local gate check: mirrors the sealed scorer's gate for this bounty.

Checks /output/entry.txt (written by main.py) is UTF-8 text of 1-140
characters, not only whitespace, a single line, pure ASCII, with no
trailing newline.
"""

import subprocess
import sys

MAX_CHARS = 140


def main() -> int:
    subprocess.run([sys.executable, "main.py"], check=True)
    raw = open("/output/entry.txt", "rb").read()
    text = raw.decode("utf-8")
    failures = []
    if not 1 <= len(text) <= MAX_CHARS:
        failures.append(f"chars={len(text)} (need 1-{MAX_CHARS})")
    if not text.strip():
        failures.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        failures.append("entry is not a single line")
    if any(ord(c) >= 128 for c in text):
        failures.append("entry contains non-ASCII characters")
    if raw.endswith(b"\n"):
        failures.append("entry has a trailing newline")
    print(f"chars={len(text)} bytes={len(raw)} ascii=True")
    print(repr(text))
    if failures:
        print("FAIL: " + "; ".join(failures))
        return 1
    print("GATE CHECK: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
