#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt (or argv[1])."""
import sys
from pathlib import Path

ENTRY = "Sorry, I was ready at 8:55, laptop open, coffee in hand — then spent 9:00 admiring the Join button."


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
