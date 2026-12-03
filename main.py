#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt):
the day the world ends, and the reason why.

The joke: 19 January 2038 at 03:14:07 UTC is the exact second the Unix
32-bit time counter overflows. Every 32-bit clock on Earth wraps at once,
and the universe bluescreens back to 1901. The date IS the punchline.
"""

import os
import sys

ENTRY = (
    "January 19, 2038, 03:14:07 UTC \u2014 every 32-bit clock on Earth "
    "overflows at once, and the universe bluescreens back to 1901."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)

    if not (1 <= len(ENTRY) <= 200):
        print(f"warning: entry is {len(ENTRY)} chars, outside 1-200", file=sys.stderr)
    if "\n" in ENTRY.strip():
        print("warning: entry is not a single line", file=sys.stderr)

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
