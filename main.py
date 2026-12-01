#!/usr/bin/env python3
"""The Funniest Deadline Excuse — V2 entry.

Writes the winning one-liner to /output/entry.txt.
Pure Python standard library only; no third-party packages.
"""

import os

EXCUSE = "My dog didn't eat my homework, he sat on the keyboard and submitted a 400-page draft of pure spaces."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
