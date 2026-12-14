#!/usr/bin/env python3
"""The funniest one-line late excuse, inside the 160-character gate."""

import os
import sys

EXCUSE = (
    "Sorry I'm late: my alarm clock and I are in a situationship — "
    "it keeps promising 7 a.m. and showing up whenever it feels like it."
)

MAX_CHARS = 160


def tidy(text):
    """Flatten to a single line and respect the character cap."""
    line = " ".join(text.split())
    return line[:MAX_CHARS].rstrip() if len(line) > MAX_CHARS else line


def save(line):
    """Persist the excuse for the sealed scorer; failures only warn."""
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(target)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass
    except OSError as err:
        print(f"warning: cannot write {target}: {err}", file=sys.stderr)


def main():
    line = tidy(EXCUSE)
    save(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
