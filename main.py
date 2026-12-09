#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun bounty entry.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production. Stdlib only.
"""

import os
from pathlib import Path

ENTRY = "I deleted the failing tests, rewrote the payment handler from memory, and hit deploy."


def main() -> None:
    # Normalise the line first: exactly one trailing newline, so the
    # gate (1–140 UTF-8 chars) can never be broken by a stray newline
    # if ENTRY is edited later, and the file never ends mid-line.
    line = ENTRY.rstrip("\n")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()
