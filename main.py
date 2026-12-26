#!/usr/bin/env python3
"""Offline entry writer: a 3 PM text from an empty coffee cup."""

import os
import stat
from pathlib import Path

LINE = (
    "hey. it's me, empty since noon. it's 3pm, you've had two meetings "
    "and zero refills. i didn't sign up to be a desk ornament."
)
MAX_CHARS = 160


def check_gate() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap {MAX_CHARS}"
    assert "\n" not in LINE, "must be a single text message"


def main() -> None:
    check_gate()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {entry} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
