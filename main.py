#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line — the expired-session notice, rewritten to be as
funny and as painful as possible — to /output/entry.txt.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 "
    "your unsaved work is gone, but your password is still wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
