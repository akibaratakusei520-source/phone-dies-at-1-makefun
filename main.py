#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes one single-line joke about a phone dying at 1% battery to
/output/entry.txt (1-140 characters).
"""

import os
import sys

LINE = (
    "At 1%, my phone isn't dying, it's negotiating: plug me in now "
    "and I'll pretend that last text you typed actually sent."
)

# Why this joke: the 1% panic is instantly recognisable, and the twist
# reframes the dying phone as a negotiator holding the unsent goodbye
# text hostage until the charger appears — warm, tight, one breath.

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > 140:
        print(f"error: line is {len(line)} chars, over the 140 limit",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
