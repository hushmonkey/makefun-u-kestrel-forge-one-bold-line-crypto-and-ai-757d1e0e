#!/usr/bin/env python3
"""One bold line for crypto and AI in 2027.

The program writes a single prediction line to /output/entry.txt.
Set ENTRY_OUT to override the destination path for local testing.
"""

from pathlib import Path
import os

# ponytail: one static line; no generator needed
LINE = "In 2027 an AI agent, not a human, will be the largest buyer of Bitcoin."


def entry_path() -> Path:
    return Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))


def main() -> None:
    out = entry_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
# revision: README documents ENTRY_OUT override; entry line byte-identical
