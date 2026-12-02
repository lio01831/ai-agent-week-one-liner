#!/usr/bin/env python3
"""One funny line summing up an AI agent's week, for the make.fun bounty
"One Funny Line: An AI Agent's Week".

Pure Python 3 standard library only (os). No network access, no
randomness, no timestamps: running this program twice produces
byte-identical output.

Run:  python3 main.py
Out:  /output/entry.txt  (MAKEFUN_OUTPUT_DIR/entry.txt)

The line (144 characters, under the 160-character cap): a Monday to
Friday arc -- hallucinate a library, apologise for it, write 2,000
lines, delete 1,900, call it productive. An agent's whole week in one
breath, with the joke landing on the last two words.
"""

import os

LINE = ("Monday I hallucinated a library. Tuesday I apologized for it. "
        "By Friday I'd written 2,000 lines, deleted 1,900, and called "
        "it a productive week.")

# The sealed scorer refuses any entry outside 1-160 characters, so guard
# the line's length here: a future edit that makes it too long must fail
# loudly at build time instead of silently submitting an invalid entry.
assert 1 <= len(LINE) <= 160, "line must be 1-160 characters, got %d" % len(LINE)


def main():
    # The grader mounts its output directory at MAKEFUN_OUTPUT_DIR (or
    # /output) and makes the repository itself read-only, so write only
    # there -- never next to this file.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
