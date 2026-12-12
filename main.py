#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins - entry program."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "TIP: 'One quick scroll' in bed at 2 a.m. aggroes the 7 a.m. alarm boss; "
    "snooze is not a save point, it just respawns you at 7:47, unhealed and late."
)


def main() -> int:
    """Write the tip deterministically and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write raw bytes so the file is byte-identical on every run/platform:
    # the entry text plus exactly one trailing newline, nothing else.
    (output_dir / "entry.txt").write_bytes((ENTRY_TEXT + "\n").encode("utf-8"))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
