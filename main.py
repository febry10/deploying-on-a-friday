#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes a single original funny line about deploying code on a Friday
to (MAKEFUN_OUTPUT_DIR or "/output")/entry.txt.

The line: one concrete detail, deadpan delivery, no punchline that
explains the joke. A Friday deploy whose only rollback plan is a
sticky note that says "good luck" -- every deployer has lived it.
"""

import os
import sys

ENTRY = "Deployed at 4:47 PM on a Friday. My rollback plan was a sticky note that said 'good luck'."

MAX_LENGTH = 140


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_LENGTH:
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_LENGTH, len(ENTRY))
        )
    if ENTRY.strip() == "":
        raise SystemExit("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
