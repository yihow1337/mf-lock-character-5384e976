#!/usr/bin/env python3
"""Write the competition artifact: the BRYN HALLOWAY LOCK video formula.

Reads entry.txt beside this file and writes it unchanged to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). No clock, no
randomness, no network: every run writes identical bytes.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
LIMIT = 1000


def load() -> str:
    """Return the formula text, checked against the gate's limits."""
    with open(SOURCE, encoding="utf-8", newline="\n") as handle:
        text = handle.read()
    if not text.strip():
        raise SystemExit("entry.txt is blank")
    if len(text) > LIMIT:
        raise SystemExit("entry.txt is %d chars, over the %d limit" % (len(text), LIMIT))
    return text


def main() -> int:
    text = load()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d chars)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
