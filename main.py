#!/usr/bin/env python3
"""Write the competition artifact: one one-liner about an AI agent's worst Monday.

The line lives in entry.txt beside this file. It is read, stripped of its
trailing newline and written to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt) with no surrounding whitespace, so every run emits the
same 131 bytes.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 140


def main():
    with open(SOURCE, encoding="utf-8") as handle:
        line = handle.read().strip()

    if not line or len(line) > MAX_CHARS:
        print(f"entry.txt holds {len(line)} chars; need 1 to {MAX_CHARS}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
