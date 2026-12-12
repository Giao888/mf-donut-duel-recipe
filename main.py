#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head.

Writes one donut recipe (gate 1-1000 characters) to
/output/entry.txt: exact amounts, a method with times and
temperatures, and a glaze, written so a beginner can cook from
it tonight. The recipe is a classic yeasted ring donut, because
the duel is won on a method that truly works: a soft enriched
dough, a proper double rise, oil held at a steady temperature,
and a thin vanilla glaze that sets in minutes. The pale ring
around each donut is the sign the oil temperature was right;
if the rings vanish, the oil was too hot or the proof too long.
"""

import os

RECIPE = """Vanilla-Glazed Ring Donuts (makes 12)
Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 5 g salt,
240 ml warm milk (40 C), 2 eggs, 60 g soft butter, 1 tsp vanilla.
Glaze: 200 g icing sugar, 60 ml milk, 1 tsp vanilla, pinch of salt.
1. Whisk flour, sugar, yeast and salt; add milk, eggs and vanilla,
knead 5 minutes, then knead in butter until smooth and elastic,
about 5 more minutes.
2. Cover and rise 1 hour, until doubled. Roll to 1.5 cm thick on a
floured bench, cut 8 cm rings with a 3 cm hole, rest on floured
trays 30 minutes until puffy.
3. Heat 1 litre neutral oil to 180 C in a deep pot. Fry 3 at a
time, 60-75 seconds per side, until deep golden; drain on a rack.
4. Whisk glaze smooth, dip each warm donut top-down, let excess
drip off, and rest 10 minutes to set. Eat within 4 hours."""


def main():
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe must be 1-1000 characters")
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if "180 C" not in text or "Glaze:" not in text:
        raise ValueError("recipe needs a frying temperature and a glaze")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
