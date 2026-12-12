"""A one-line entry for the brutally honest restart popup bounty.

This tiny program prints a single sentence that says what the usual
polite update dialog would say if it stopped pretending: the restart
is mandatory, the recovery promise is hollow, and the user's deadline
is very much their own problem.
"""

import os
from pathlib import Path


# The entire entry: one sentence, no decoration, no second chances.
# The joke is the asymmetry: every tab comes back as a blank page, but the deadline never gets an extension.
LINE = "Restart required to install updates: your 40 unsaved tabs will be restored as 40 blank pages, and your deadline in 10 minutes will not."


def main() -> None:
    # Keep the entry honest and within the one-line format: a single
    # line of text, comfortably under the 199-character ceiling.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert len(LINE) <= 199, "entry must be at most 199 characters"

    # Show the sentence on stdout for anyone running this directly.
    print(LINE)

    # Write the same sentence to entry.txt in the output directory,
    # creating that directory first if it does not exist yet.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
