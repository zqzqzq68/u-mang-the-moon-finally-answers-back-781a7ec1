#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun bounty entry (program/v1).

Writes a single line of text, in the Moon's own voice, to
/output/entry.txt. The line answers four billion years of wishes,
howls and late-night promises with one wry comeback. The program is
fully deterministic: every run writes the exact same bytes, so the
two grading runs agree.

Gate (from the published rules): /output/entry.txt must be UTF-8
text of 1 to 240 characters, not only white space.
"""

from __future__ import annotations

import os
import sys

# The Moon's answer. One line, no trailing newline in the entry
# itself: the gate counts characters, so the file holds exactly the
# line and nothing else.
LINE = (
    "Four billion years of wishes, howls, and 2 a.m. promises \u2014 "
    "and not one of you has ever wished me a good night."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def check_line(line: str) -> None:
    """Enforce the sealed scorer's gate before writing anything."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(line)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    line.encode("utf-8")  # must be valid UTF-8 text


def verify_written(path: str, expected: str) -> None:
    """Read the file back and prove it holds exactly the entry.

    A write that silently truncated or re-encoded the line would pass
    the pre-write gate but fail the sealed scorer, so the program
    refuses to exit 0 unless the bytes on disk match the line.
    """
    with open(path, "r", encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != expected:
        raise ValueError(
            f"read-back mismatch: disk holds {len(on_disk)} characters, "
            f"expected {len(expected)}"
        )


def main() -> int:
    check_line(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    verify_written(OUTPUT_PATH, LINE)
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH} (read-back verified)")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
