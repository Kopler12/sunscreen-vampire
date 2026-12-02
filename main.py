#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (<=199 chars) selling sunscreen to a vampire
to /output/entry.txt. Deterministic, no network, no reads outside the repo.
"""

import os

ENTRY = (
    "SPF 5000, dermatologist-tested on the undead: one dab and you can "
    "finally do brunch in the sun \u2014 no sizzle, no smoke, no dramatic "
    "cape-flap back into the shade."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
