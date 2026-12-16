#!/usr/bin/env python3
"""The Printer's Defence — one line, first person, from a jammed office printer.

Deterministic: the same bytes on every run. Writes to
$MAKEFUN_OUTPUT_DIR/entry.txt, else $OUTPUT_DIR/entry.txt,
else /output/entry.txt, creating the parent directory.
"""

import os

LINE = (
    "Your Honour, I didn't jam — I fainted. He fed me 'final_v9_REAL', "
    "300 pages, single-sided, in colour, then kicked me for choking."
)


def output_path() -> str:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
