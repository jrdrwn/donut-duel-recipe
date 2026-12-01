#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe (<=1000 chars) to /output/entry.txt.
Deterministic: same bytes on every run. No network, no randomness.
Usage: python3 main.py [--verify]
"""

import os
import sys

ENTRY = """FLUFFY HIGH-PROTEIN DONUTS (makes about 24)

Mix 1 kg high-protein flour, 11 g instant yeast, 120 g sugar and 12 g salt. Warm 400 ml milk to 38°C, whisk in 4 eggs and 100 g melted butter, then combine. Knead 10 min until smooth and elastic; it should pass the windowpane test. Cover and proof 60 min at 28°C until doubled. Roll 1 cm thick, dip the cutter in flour so rings release cleanly, cut 8 cm rings, rest 20 min. Fry in oil at 170°C, 60-90 s per side, until deep golden. Drain on a rack, never on paper.

TOPPINGS: 1) Vanilla glaze: whisk 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. 2) Cinnamon sugar: toss hot donuts in 100 g sugar + 2 tsp cinnamon.

TIPS: 1) Hold oil at 170°C with a thermometer; cooler oil soaks in greasy, hotter burns outside while raw inside. 2) Do not over-proof: if a poked dent springs back slowly, fry now. 3) Rest cut donuts 20 min before frying for a soft crumb, and never stack hot donuts; trapped steam makes them soggy."""


def main() -> int:
    verify = "--verify" in sys.argv
    text = ENTRY
    if verify:
        print(text)
        print(f"\n[verify] characters: {len(text)} (limit 1000)")
        print(f"[verify] bytes: {len(text.encode('utf-8'))}")
        print(f"[verify] valid: {1 <= len(text) <= 1000 and text.strip() != ''}")
        return 0
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
