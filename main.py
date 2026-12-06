#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single bold sentence predicting Bitcoin in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate (from the bounty rules): entry.txt must be UTF-8 text of 1 to
200 characters, not only white space. This program validates that
gate itself and exits non-zero on any violation.
"""

import os
import sys

LINE = (
    "In 2027, the largest Bitcoin holder on Earth will be an AI \u2014 "
    "and it will still ask its owner for permission to spend a "
    "single satoshi."
)

MAX_CHARS = 200


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    # Round-trip check: what landed on disk must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != line + "\n":
        print("error: written entry does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
