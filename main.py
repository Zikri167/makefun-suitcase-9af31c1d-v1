#!/usr/bin/env python3
"""Write the suitcase's one line to the output file."""

import sys
from pathlib import Path

ENTRY = "Day four by your door, still sealed around that wet swimsuit: you showered, slept, moved on. I'm still on the trip."


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
