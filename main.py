"""The Funniest Deadline Excuse — entry writer.

Writes the winning one-line deadline excuse to /output/entry.txt.
Pure Python standard library only; no third-party packages.
"""

import os

# The excuse is built from two named parts: a SETUP that plants one
# concrete, specific mishap, and a PUNCHLINE that lands the twist on the
# last words. Joining them in code keeps the structure explicit.
SETUP = "My toddler renamed the final file 'poop_final_FINAL2' "
PUNCHLINE = "and I couldn't find it before the meeting."
ENTRY = SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
