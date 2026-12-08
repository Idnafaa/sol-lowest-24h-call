#!/usr/bin/env python3
"""One bold call on Solana's lowest print over the next day.

Read of the tape at build time (8 Dec 2026, ~16:00 UTC): SOL was
changing hands near $58.81, down about 4.2% on the day, with the
session low already down at $58.58 and each rebound capped below
the previous high.  A shelf of bids sits near the $56.49 low from
two days earlier, so the path of least resistance is a stop-run
through the round $58 handle that tags that shelf before any
serious defence shows up.  The call below commits to $56.17.
"""

import os

# The prediction is assembled from three pieces so the number, the
# evidence, and the mechanism each stay easy to audit on their own.
CALL = "$56.17"
HEADLINE = "SOL's 24h low"
EVIDENCE = "$58.58 already cracked today, lower highs cap every bounce"
MECHANISM = "stops under $58 cascade into the $56.49 shelf before buyers defend it"

CHAR_FLOOR = 1
CHAR_CEILING = 180
DEFAULT_FOLDER = "/output"
FOLDER_VARS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def build_line():
    """Stitch the pieces into the single judged sentence."""
    return f"{CALL} \u2014 {HEADLINE}: {EVIDENCE}, and {MECHANISM}."


def check_line(line):
    """Refuse to ship anything outside the gate's shape.

    The harness wants one row of UTF-8 text between 1 and 180
    characters, with real content rather than bare whitespace.
    """
    if not line.strip():
        raise ValueError("prediction line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must stay on one row")
    if not CHAR_FLOOR <= len(line) <= CHAR_CEILING:
        raise ValueError(
            "prediction is %d chars, gate allows %d..%d"
            % (len(line), CHAR_FLOOR, CHAR_CEILING)
        )
    return line


def output_folder():
    """Pick the first configured output folder, else the default."""
    for name in FOLDER_VARS:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    return DEFAULT_FOLDER


def write_entry(line, folder):
    """Persist the line as entry.txt with no trailing newline."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main():
    write_entry(check_line(build_line()), output_folder())


if __name__ == "__main__":
    main()
