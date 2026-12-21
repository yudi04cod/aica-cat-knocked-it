#!/usr/bin/env python3
"""Aica Cat Knocked It - one-line make.fun entry."""
import os
from pathlib import Path

LINE = "I didn't knock your mug off the counter — I liberated it from a life of sitting there looking at me, and frankly it thanked me on the way down."


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line must be 1..280 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
