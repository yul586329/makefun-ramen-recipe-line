#!/usr/bin/env python3
"""Emit the one line for the make.fun bounty
"One-Line Recipe for the Perfect Bowl of Ramen".

One sentence, but a cookable one: the broth build, the noodles cooked
apart so they stay springy, the bowl seasoned before the pour, the
toppings, and the rule the title names — never boil the noodles in
the broth, or the starch clouds the soup and the noodles go soft.
"""
import os
from pathlib import Path

ENTRY = ("Simmer stock with ginger, garlic and miso 20 min; cook "
         "noodles 2 min separately; season bowl with soy, sesame oil, "
         "chili crisp; top egg, scallion, nori; pour broth over, "
         "never boil noodles in it.")
LIMIT = 200


def validate(entry):
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty, no surrounding space")
    if len(entry) > LIMIT:
        raise ValueError(f"entry is {len(entry)} chars, limit is {LIMIT}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(entry.count(mark) for mark in ".!?") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def check_steps(entry):
    # A recipe, not a shopping list: broth, separate noodles, seasoned
    # bowl, toppings, pour — in cooking order, rule last.
    steps = ("Simmer stock", "cook noodles 2 min separately",
             "season bowl", "top egg, scallion, nori",
             "pour broth over, never boil noodles in it")
    positions = []
    for step in steps:
        if step not in entry:
            raise ValueError(f"the recipe lost a step: {step!r}")
        positions.append(entry.index(step))
    if positions != sorted(positions):
        raise ValueError("the steps are out of cooking order")


def main():
    validate(ENTRY)
    check_steps(ENTRY)
    shipped = (Path(__file__).resolve().parent / "entry.txt").read_text(
        encoding="utf-8").strip()
    if shipped != ENTRY:
        raise ValueError("entry.txt and ENTRY disagree")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
