#!/usr/bin/env python3
"""Write the honest restart-required popup line to /output/entry.txt."""

import os

ENTRY = "Restart required to install updates. Your 40 unsaved tabs and the report due in 20 minutes will not survive this. Neither will your will to live."
# The joke lands on worst-moment timing: the restart arrives twenty minutes
# before a deadline, when forty unsaved tabs are the only copy of the work,
# and the popup cheerfully admits it is about to destroy all of it.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
