#!/usr/bin/env python3
"""The Friday Afternoon Alibi.

Writes the one-line excuse to /output/entry.txt. Deterministic, no network,
no input: the entry text is fixed in this file.
"""

import os
from pathlib import Path

ENTRY = "I deleted the client folder at 4:58pm on Friday and filed it under routine cleanup, so the restore is booked for Monday and the blame is already logged."


def main():
    # The gate allows 1 to 160 UTF-8 characters, not only white space.
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError("entry text fails the 1-160 character gate")
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
