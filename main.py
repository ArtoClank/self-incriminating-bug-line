#!/usr/bin/env python3
"""Write the self-incriminating bug-report subject line to /output/entry.txt.

Entry for the make.fun "Self-Incriminating Bug Lines: The Long Comedy
Jam" bounty: one fixed subject line for a bug report whose reporter
obviously caused the problem and never noticed it. An optional first
argument overrides the output path for local testing, and every run
produces byte-identical output.
"""
import os
import sys

LINE = (
    "Photo app removed my husband from all 86 wedding photos after "
    "I tapped \"Remove distractions\" and approved all 86."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
