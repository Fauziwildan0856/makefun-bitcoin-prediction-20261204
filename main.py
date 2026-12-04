#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry writer (stdlib only).

Writes the forecast for the 6 December 2026 close to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies the
gate from the kit's RULES.txt: UTF-8 text of 1 to 280 characters,
not only white space.
"""

import os
import re
import sys

ENTRY = (
    "Bitcoin closes 6 December at $52,750. The 3 December flush to "
    "$50,855 on the quantum warning liquidated $2.64B yet held $50,000 "
    "- sellers are spent. The bounce stalls at $53,000-$54,000 former "
    "support, just above my call. Wrong if the close breaks $50,000; "
    "then $48,000 is next."
)

MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    # Read back and verify the gate: UTF-8, 1-280 chars, not only whitespace.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()

    if text != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry is {len(text)} chars, outside 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if not re.search(r"\$\d[\d,]*", text):
        # Judge criterion 1: the call must name a definite USD price.
        print("entry names no definite dollar price", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
