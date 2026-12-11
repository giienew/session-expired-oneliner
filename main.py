#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-199 characters, not only white space, one line.
"""
import os
import sys

LINE = (
    "Session expired. Log in again and the form you spent twenty "
    "minutes on will be right where you left it: nowhere."
)


def main() -> int:
    if not (1 <= len(LINE) <= 199) or not LINE.strip() or "\n" in LINE:
        print(f"gate fail: {len(LINE)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
