#!/usr/bin/env python3
"""Entry for The Funniest One-Line Late Excuse on make.fun.

Writes a single-sentence excuse (1-160 characters) to /output/entry.txt.
Set ENTRY_OUTPUT to override the destination, e.g. for local testing.
"""

import os
import stat
import sys

EXCUSE = (
    "Sorry I'm late: I set five alarms, and they unionized "
    "and negotiated a later start time."
)


def main() -> int:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

    try:
        parent = os.path.dirname(output_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
        os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError as error:
        print(f"warning: could not write {output_path}: {error}", file=sys.stderr)

    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
