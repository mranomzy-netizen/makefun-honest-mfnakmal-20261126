#!/usr/bin/env python3
"""Write one honest line to /output/entry.txt."""

# Honest but not useful: the meeting problem is the real vacation problem.
import os
from pathlib import Path

LINE = "I don't need a vacation; I need a meeting where nobody says 'quick sync'."

OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
