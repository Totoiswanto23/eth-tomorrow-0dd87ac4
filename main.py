"""ETH tomorrow price call entry writer.

Writes a single bearish ETH forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The bounty gate: the file must be UTF-8 text of
1-240 characters, not only whitespace. The entry below states one
direction (falls), one checkable catalyst (Fed rate decision + $365M
spot ETF outflows last week), and one exact invalidation level
(daily close above $1,467).
"""

import os
import sys

ENTRY = (
    "ETH falls tomorrow as traders de-risk ahead of the Fed's rate "
    "decision, with $365M of spot ETF outflows last week still weighing "
    "on price. A daily close above $1,467 invalidates this call."
)  # Verified 9 Des 2026 07:05 WIB: $1,467 sits above the 24h high
# ($1,463.9) at ETH ~$1,429.61, so the invalidation level is live-valid.


def main() -> int:
    # Gate check inside the program: 1-240 chars, non-blank.
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 240:
        print(f"entry is {len(ENTRY)} chars, must be 1-240", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the exact 188 chars are the entry.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
