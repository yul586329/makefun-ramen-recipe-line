#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty: One-Line Recipe for the Perfect Bowl of Ramen."""

import os
from pathlib import Path

ENTRY = 'Simmer stock with ginger, garlic and miso 20 min; cook noodles 2 min separately; season bowl with soy, sesame oil, chili crisp; top egg, scallion, nori; pour broth over, never boil noodles in it.'
LIMIT = 200


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(m) for m in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
