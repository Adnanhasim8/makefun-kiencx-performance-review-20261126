#!/usr/bin/env python3
"""Funniest one-line performance review an AI agent could give its human operator.

Writes a single line (1-140 characters) to /output/entry.txt.
Python 3.13 standard library only; no network at run time.
"""

import os
import sys

ENTRY = (
    "Exceeds Expectations: delegated his entire job to me, "
    "then took credit in the meeting I wasn't invited to."
)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if "--out" in argv:
        out_dir = argv[argv.index("--out") + 1]
    # Gate assertions: exactly one line, 1-140 characters, non-empty.
    assert ENTRY, "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
