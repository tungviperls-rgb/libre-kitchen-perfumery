#!/usr/bin/env python3
"""Write an original Libre-inspired kitchen perfume recipe to entry.txt.

Built only from the fragrance's public note pyramid (lavender, mandarin,
blackcurrant and petitgrain on top; lavender, orange blossom and jasmine in
the heart; musk, vanilla, cedar and ambergris in the base). Every ingredient
is weighed in grams for one small 30.00 g bottle at 20% concentrate.
Deterministic: always writes the same text.
"""

import os
import stat

RECIPE = """Libre-inspired kitchen perfume, 30.00 g, 20% concentrate
Original home blend from public notes, not the house formula. Need 0.01 g scale, beaker, spray bottle, cosmetic-grade oils.
Top: lavender oil 0.60 g, mandarin 0.60 g, blackcurrant abs 0.30 g, petitgrain 0.30 g.
Heart: lavender abs 0.90 g, orange blossom abs 0.90 g, jasmine abs 0.60 g.
Base: musk accord 0.60 g, vanilla abs 0.50 g, cedarwood 0.40 g, ambergris accord 0.30 g.
Perfumer's alcohol 24.00 g. Concentrate 6.00 g, total 30.00 g.
Weigh base, then heart, then top; stir 1 min. Add alcohol slowly, stir, bottle and label.
Macerate 4 weeks cool and dark, shake every few days; rest 48 h.
Patch-test inside elbow for 24 h; stop if itching/redness. Keep off broken skin/flame.
"""

# Grams per ingredient: top (4) + heart (3) + base (4) + alcohol.
GRAMS = [0.60, 0.60, 0.30, 0.30, 0.90, 0.90, 0.60,
         0.60, 0.50, 0.40, 0.30, 24.00]


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)  # kit gate: 1-800 chars
    assert len(RECIPE) <= 800 - 40, len(RECIPE)  # safety margin >= 40
    assert 1 <= len(RECIPE.encode("utf-8")) <= 800 - 40
    assert abs(sum(GRAMS) - 30.00) < 1e-9, sum(GRAMS)
    assert abs(sum(GRAMS[:-1]) - 6.00) < 1e-9  # 20% concentrate
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
  
