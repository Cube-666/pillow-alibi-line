#!/usr/bin/env python3
"""Write the pillow's one-line defence for making its owner late.

The competition gate accepts UTF-8 text of 1 to 160 characters in
/output/entry.txt. The line is validated against that gate before it
is written. When /output is not writable (a local trial run), the
line lands in ./entry.txt instead and is printed.
"""

import os
import sys

# The pillow's alibi is obedience: it only ever granted the exact
# extension its owner begged for at 2 a.m. -- it just granted it
# over and over, all morning.
LINE = (
    "In my defence, I only did what you begged for at 2 a.m. — "
    "'five more minutes.' I just granted it nine times, until noon."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("alibi must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("alibi must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"alibi is {len(line)} characters; cap is {MAX_CHARS}"
        )
    return line


def output_path() -> str:
    """Prefer the grader's /output directory; fall back to the cwd."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    line = check(LINE.strip())
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
