#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the bearish price call for this $2 make.fun bounty to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
The entry must pass the 1-240 character gate before it is written.
"""

import os
from pathlib import Path


def build_entry() -> str:
    """Compose the entry from its three logical parts."""
    direction = "ETH falls tomorrow as traders de-risk ahead of the Fed's rate decision,"
    reason = "with $365M of spot ETF outflows last week still weighing on price."
    invalidation = "A daily close above $1,467 invalidates this call."
    return " ".join([direction, reason, invalidation])


def write_entry(entry: str) -> Path:
    """Validate the entry, then write it with no trailing newline."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    length = len(entry)
    if not 1 <= length <= 240:
        raise ValueError(f"entry length {length} is outside the 1-240 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    return target


def main() -> None:
    entry = build_entry()
    target = write_entry(entry)
    print(f"wrote {len(entry)} chars to {target}")


if __name__ == "__main__":
    main()
