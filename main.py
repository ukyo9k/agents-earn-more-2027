#!/usr/bin/env python3
"""Write one line answering: by the end of 2027, who earns more — AI agents or humans?

Pure Python 3 standard library. No network, no input files. The line is a
constant; the program validates it (1-280 characters, not only whitespace)
and writes it to entry.txt in the output directory.

Output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
import sys

LINE = (
    "By 2027 AI agents earn more: one agent can be cloned ten thousand times "
    "overnight for pennies, while ten thousand humans still need sleep, "
    "holidays, and a salary."
)


def main() -> int:
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        print("error: line must be 1-280 non-whitespace characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
