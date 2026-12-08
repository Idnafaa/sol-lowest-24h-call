"""One-line SOL 24-hour low call for the make.fun prediction bounty.

The program is deliberately deterministic: the market read was made at
build time (SOL near $58.81, down about 4.15% on the day, with the
session low already through $58.58), and the entry is that single call.
Running it only materialises the line where the harness expects it.
"""

from __future__ import annotations

import os
from pathlib import Path

# The call is stored as ordered fragments so the price, the trigger and
# the downside shelf stay readable as separate pieces of the argument.
_PRICE = "$56.17"
_OPENING = "SOL's 24h low:"
_EVIDENCE = "$58.58 already cracked today"
_STRUCTURE = "lower highs cap every bounce"
_CASCADE = "stops under $58 cascade into the $56.49 shelf"
_DEFENCE = "before buyers defend it"


def compose_call() -> str:
    """Join the fragments into the single judged line."""
    clauses = [
        f"{_PRICE} \u2014 {_OPENING} {_EVIDENCE}",
        _STRUCTURE,
        f"and {_CASCADE} {_DEFENCE}.",
    ]
    return ", ".join(clauses)


def resolve_output_dir(environ: dict[str, str] | None = None) -> Path:
    """Pick the harness output directory, honouring its env overrides."""
    env = os.environ if environ is None else environ
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        candidate = env.get(variable, "").strip()
        if candidate:
            return Path(candidate)
    return Path("/output")


def check_gate(line: str) -> None:
    """Fail loudly rather than emit a line the sealed gate would reject."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1-180")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must stay on one line")
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    line.encode("utf-8")  # raises if the text cannot be UTF-8


def main() -> None:
    line = compose_call()
    check_gate(line)
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_bytes(line.encode("utf-8") + b"\n")
    print(f"wrote {len(line)}-character call to {target}")


if __name__ == "__main__":
    main()
