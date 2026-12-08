#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static line; no generator needed
LINE = "In 2027 an AI agent, not a human, will be the largest buyer of Bitcoin."

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
# revision: README documents ENTRY_OUT override; entry line byte-identical
