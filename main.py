#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule to /output/entry.txt.
"""

import os

ENTRY = "Works on my machine means the bug lives in the diff between machines: diff the environments before you diff the code."

OUTPUT = "/output/entry.txt"


def main():
    # The gate requires 1-200 UTF-8 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(tmp, 0o644)
    os.replace(tmp, OUTPUT)


if __name__ == "__main__":
    main()
