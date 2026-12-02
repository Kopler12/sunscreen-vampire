#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - a one-line pitch, written to a file.

For most people sunscreen prevents a sunburn. For a vampire it prevents
an obituary. This little program builds that pitch from fixed pieces,
checks it fits the rules, and saves it as exactly one line.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199

# The pitch, assembled in order: product, promise, proof, punchline.
_PRODUCT = "SPF 5000 isn't makeup, it's daytime life insurance: "
_PROMISE = "one coat and sunrise stops being a death sentence — "
_PROOF = "brunch outside, zero sizzle, zero ash pile, "
_PUNCHLINE = "cape purely for fashion now."

ENTRY = _PRODUCT + _PROMISE + _PROOF + _PUNCHLINE


def validate(entry: str) -> None:
    """Fail loudly if the entry ever breaks the contest rules."""
    assert entry, "entry must not be empty"
    assert len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, limit is {MAX_CHARS}"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
