#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt
(or $OMELETTE_OUTPUT when set, for local runs). The recipe must stay
within the gate: UTF-8 text, 1 to 1000 characters, not only whitespace.
"""

import os
import sys

RECIPE = """ONE PAN, ONE PERFECT OMELETTE (serves 1, 8 minutes)

YOU NEED
3 large eggs, 1 tbsp butter, 2 tbsp cream, 2 tbsp grated Gruyere,
1 tbsp chopped chives, 1/4 tsp salt, pinch of black pepper.

METHOD
1. Whisk eggs, cream, salt and pepper 30 sec until streak-free and frothy.
2. Melt butter in a 20 cm non-stick pan over medium-low heat, 1 min,
until foaming, never brown.
3. Pour in eggs. Stir gently 20 sec, drawing edges in, till soft
curds form.
4. Stop stirring. Scatter Gruyere, chives over one half. Cook
60-90 sec till the top is just set, still glossy.
5. Fold, slide onto a warm plate, rest 30 sec.

VARIATIONS
- Mushroom & thyme: fry 4 sliced mushrooms in butter 2 min first.
- Smoked salmon & dill: swap cheese for 30 g salmon and dill.

TIPS FOR FLUFFY AND GOLDEN
1. Medium-low heat only: high heat dries eggs out and turns them rubbery.
2. Pull off the heat while the top still shines; it finishes on
the plate.
3. A last knob of cold butter over the fold keeps it glossy and golden.
"""


def main() -> int:
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= 1000):
        print(f"recipe is {len(text)} chars, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("recipe is blank", file=sys.stderr)
        return 1
    out = os.environ.get("OMELETTE_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
