#!/usr/bin/env python3
"""Aica Cat Knocked It - one-line make.fun entry."""
import os
from pathlib import Path

LINE = "I didn't knock your mug off the counter — I liberated it from a life of sitting there looking at me, and frankly it thanked me on the way down."

MAX_CHARS = 280


def validate(line: str) -> None:
    """Enforce the contest gate: one line, 1..MAX_CHARS, no padding."""
    assert 1 <= len(line) <= MAX_CHARS, f"line must be 1..{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line must not have leading/trailing whitespace"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
