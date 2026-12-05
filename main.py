#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line -- make.fun entry.

Writes a single line, at most 199 characters: a resignation letter in
the alarm clock's own voice, to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

Pure Python standard library, no dependencies, fully deterministic:
every run writes the exact same line.
"""

import os
import sys

LINE = (
    "Effective immediately, I resign: five years of 6 a.m. snooze-slaps, "
    "zero thank-yous, and an owner who blames me for his own snooze "
    "button. My last day is today \u2014 good luck waking up."
)

MAX_CHARS = 199


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(
            "entry must be 1..%d chars, got %d" % (MAX_CHARS, len(text)),
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in text):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Verify the write round-trips: the gate reads this file back, so
    # confirm what landed on disk is exactly the validated line.
    with open(path, encoding="utf-8", newline="\n") as f:
        if f.read() != text:
            print("entry.txt does not match the validated line", file=sys.stderr)
            return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
