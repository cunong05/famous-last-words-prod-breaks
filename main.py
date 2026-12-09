#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun bounty entry.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production. Stdlib only.
"""

import os
from pathlib import Path

ENTRY = "I deleted the failing tests, rewrote the payment handler from memory, and hit deploy."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
