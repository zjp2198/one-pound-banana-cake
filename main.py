#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes a complete classic banana cake recipe (one pound each of flour,
butter, sugar, eggs and very ripe bananas, every amount in pounds and
grams) to /output/entry.txt. Python 3, no dependencies.
"""

import os

RECIPE = """Heat oven to 350\u00b0F (175\u00b0C). Grease a 9x13-inch pan.

Beat 1 lb (454 g) softened butter with 1 lb (454 g) sugar for 3 minutes until pale. Beat in 1 lb (454 g) eggs (about 9) one at a time. Mash 1 lb (454 g) very ripe bananas (about 4) and 1 tsp vanilla; stir in. Fold in 1 lb (454 g) flour, 2 tsp baking powder, 1/2 tsp salt until no dry streaks remain.

Bake 40-45 minutes until golden, the centre springs back and a skewer shows a few moist crumbs. Cool 15 minutes; turn out. Serve warm: buttery and banana-scented, a tender crumb that melts in your mouth.

VARIATIONS
1. Spiced walnut: add 1 tsp cinnamon, 1/2 tsp nutmeg, 1 cup walnuts.
2. Chocolate swirl: mix 1/2 cup cocoa into half the batter; marble it.

TIPS
1. Moist crumb: use black-skinned bananas; their sugars and moisture keep it tender for days.
2. Even rise: cream butter and sugar the full 3 minutes; trapped air lifts the cake evenly.
3. Banana flavour: mash, never slice, the bananas; if the batter smells of banana, it is enough."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
