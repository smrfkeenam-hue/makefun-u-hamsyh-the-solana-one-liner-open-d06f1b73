"""The Solana One-Liner Open — entry writer.

Writes one line of copy pitching Solana to someone who has never used
the network, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure Python stdlib, no network. The line is validated against the same
gate the sealed scorer applies (1-200 UTF-8 characters, not only
whitespace) and round-trip-verified byte for byte before exiting.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "On Solana, paying for coffee costs less than a cent "
    "and lands before the barista finishes pouring it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Sealed gate: 1-200 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 200):
        print(f"entry is {len(ENTRY)} chars, outside 1-200", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("entry has leading or trailing whitespace", file=sys.stderr)
        return 1

    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    out_path.write_bytes(data)

    # Round-trip verification: what we wrote must be exactly the entry.
    if out_path.read_bytes() != data:
        print("round-trip verification failed", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} chars to {out_path}: {ENTRY}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
