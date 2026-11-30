#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — a make.fun entry.

Writes a single complaint line, in a pet's voice, to ``entry.txt`` in the
output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The line: a work-from-home pet tallies its meeting attendance and its
casualties, and reports its reward — a promotion to the lap.
"""

import os
from pathlib import Path

LINE = (
    "The human works from home now. I have attended 63 meetings, "
    "knocked over 4 coffees, and been promoted to lap."
)


MAX_CHARS = 140  # the gate accepts UTF-8 text of 1 to 140 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
