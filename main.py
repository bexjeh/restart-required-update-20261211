#!/usr/bin/env python3
"""Write one brutally honest restart-required popup line to entry.txt."""
import os

# The joke is a specific confession: one exact hour (2 a.m.), one exact
# thing (the resignation letter), one exact witness (the boss) — and the
# restart kills it before anyone ever knows it existed.
ENTRY = "Restart required to install updates. Your 2 a.m. resignation letter dies now. Your boss will never know you quit."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
