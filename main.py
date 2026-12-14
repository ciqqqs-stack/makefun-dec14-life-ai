#!/usr/bin/env python3
"""One Line, Real Laughs: life with an AI assistant.

The comfort of a perfect memory, reframed in the last clause as a
witness. Writes the line to entry.txt in MAKEFUN_OUTPUT_DIR or /output.
"""
import os
from pathlib import Path

LINE = "My AI assistant remembers everything I tell it, which is comforting — except now there's a witness."
MAX_CHARS = 140
MAX_WORDS = None


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if MAX_WORDS is not None and len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words, limit is {MAX_WORDS}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
