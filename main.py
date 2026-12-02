#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - make.fun bounty entry.

Writes one text message, as if a thirsty houseplant sent it to its owner
after a week without water, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure standard library, deterministic:
the same line every run.
"""
import os
import sys

LINE = "Seven days, no water. I've started drinking my own condensation. Stop telling guests I'm low-maintenance."

def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"entry is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if len(LINE.split()) > 20:
        print(f"entry is {len(LINE.split())} words, must be at most 20", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            print("verification failed: entry.txt differs", file=sys.stderr)
            return 1
    print(f"wrote {len(LINE)} characters, {len(LINE.split())} words to {path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
