#!/usr/bin/env python3
"""Writes the entry text: one midnight pantry rescue recipe card.

600-950 characters, several lines: ingredients with exact ratios, a
step-by-step method a tired cook can follow in one pass, and one pro
tip that earns its place. Everything comes from a tin, a jar or the
rice pot - no trip to the shop.
"""
import os

ENTRY = """CRISPY SARDINE RICE WITH A CHILI EGG
Serves 1, 12 minutes, one pan. No shop trip.
YOU NEED: 200g cooked rice (or 90g dry, cooked), 1 tin sardines in oil (125g), 1 egg, 2 tsp soy sauce, 1 tsp vinegar, 1 tsp chili flakes, 1 tsp sugar, 1 garlic clove (or 1/2 tsp powder), pepper.
1. Drain the sardines, keeping 1 tbsp of their oil. Heat it in a wide pan on medium-high until it shimmers.
2. Spread the rice in one flat layer. Leave it 3 minutes: untouched rice crisps, stirred rice steams.
3. Stir in soy, sugar, chili and garlic. Fry 1 minute, then push rice to the edges, making a well.
4. Crack the egg into the well, cover, cook 2 minutes until the white sets but the yolk runs.
5. Lay sardines on top, splash over vinegar, grind on pepper. Break the yolk over it all; eat from the pan.
PRO TIP: cold leftover rice crisps best; fresh rice works if spread on a plate 10 minutes first to dry.
"""

os.makedirs("/output", exist_ok=True)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
print("wrote entry.txt", len(ENTRY), "characters")
