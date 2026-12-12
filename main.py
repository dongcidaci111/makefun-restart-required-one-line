#!/usr/bin/env python3
"""One-line honest restart popup for the make.fun bounty."""

LINE = "Restart required to install updates: your 40 unsaved tabs will be restored as 40 blank pages, and your deadline in 10 minutes will not."

import os


def main():
    # The bounty asks for exactly one line, at most 199 characters:
    # the brutally honest restart popup that arrives mid-work.
    # The sting: the tabs come back blank, the deadline does not move.
    assert "\n" not in LINE and len(LINE) <= 199
    print(LINE)
    # Judges read /output/entry.txt; locally MAKEFUN_OUTPUT_DIR points there.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
