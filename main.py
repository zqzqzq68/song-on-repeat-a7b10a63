"""Write the one-line entry for the song-on-repeat bounty."""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from verses import build_line

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("entry must be one non-blank line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
