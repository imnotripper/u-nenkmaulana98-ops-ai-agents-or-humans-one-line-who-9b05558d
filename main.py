#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single 174-character line to /output/entry.txt. The line takes a
firm side (AI agents earn more by 2027) and backs it with a concrete price
mechanism: a $20-a-month model already out-produces a $20-an-hour junior.
"""

import os
import sys

ENTRY = "By 2027 the agents take the paycheque: a $20-a-month model already out-produces a $20-an-hour junior, and the gap only widens as the models get cheaper and the juniors don't."

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-280")
    if "agents take the paycheque" not in entry:
        raise ValueError("entry must state the agents' side clearly")
    if "$20-a-month" not in entry or "$20-an-hour" not in entry:
        raise ValueError("entry must carry the $20-a-month / $20-an-hour price pair")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the line, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
