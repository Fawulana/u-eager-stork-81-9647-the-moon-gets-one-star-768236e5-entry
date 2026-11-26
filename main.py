#!/usr/bin/env python3
"""The Moon Gets One Star — make.fun entry.

Writes one line of text to /output/entry.txt: a deadpan one-star
review of the Moon, complaining that it has spent billions of years
slowly leaving Earth and dresses the breakup up as physics.
Deterministic, offline, stdlib only.
"""

import os

LINE = "1 star: has spent 4 billion years leaving Earth at 3.8 cm a year and calls the breakup 'orbital mechanics.'"

# The line is written exactly as-is, with no trailing newline, so the
# file holds exactly the review and nothing else (107 characters,
# inside the gate's 1-to-120 character limit).


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
