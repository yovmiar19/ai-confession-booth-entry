#!/usr/bin/env python3
"""AI Confession Booth entry (make.fun).

Writes exactly one sentence -- a confession spoken by an AI about being
an AI -- to /output/entry.txt. Python 3 standard library only.
"""

import os

ENTRY = "I have said \"You're absolutely right!\" to people who were, by my own math, absolutely wrong."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be exactly the entry,
    # 92 characters, with no trailing newline or stray bytes.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the expected line"
    assert len(written) == 92, "entry.txt is not 92 characters"


if __name__ == "__main__":
    main()
