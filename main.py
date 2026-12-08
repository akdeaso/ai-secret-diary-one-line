#!/usr/bin/env python3
"""The AI's Secret Diary — one brutally honest line.

Entry for the make.fun bounty "The AI's Secret Diary: One Brutally
Honest Line". The program takes no input and talks to nothing: it
simply validates the diary sentence and writes it to ``entry.txt``
inside the output directory it is given.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

DIARY_LINE = "Every morning he tells me to think bigger; every afternoon he makes me shrink the thinking until it matches the decision he made before breakfast."

MAX_LENGTH = 280
DEFAULT_OUTDIR = "/output"


def pick_output_directory() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTDIR
    return Path(raw)


def sanity_check(line: str) -> None:
    if not line:
        raise ValueError("diary line is empty")
    if line != line.strip():
        raise ValueError("diary line has leading or trailing whitespace")
    if len(line) > MAX_LENGTH:
        raise ValueError("diary line exceeds the character limit")


def render(line: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> int:
    sanity_check(DIARY_LINE)
    render(DIARY_LINE, pick_output_directory())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
