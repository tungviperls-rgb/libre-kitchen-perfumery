#!/usr/bin/env python3
"""Emit an original Libre-inspired kitchen perfume recipe as entry.txt.

Design choices (v3): lavender and orange blossom carry the blend, as in
Libre's public pyramid, while a fuller vanilla-musk base warms the drydown
and cedar/ambergris stay restrained so they never turn woody or salty.
Two-stage method for a beginner: rest the neat concentrate a day before
diluting in three alcohol pours, then macerate and paper-test weekly.
One 30.00 g bottle at 20% oils; every ingredient weighed in grams.
Deterministic: the same text is written on every run.
"""

import os
import stat

RECIPE = """Beginner Libre-inspired spray, 30.00 g, 20% oils (original, not YSL's formula)
Lavender + orange blossom lead; vanilla-musk warms the drydown.
Kit: 0.01 g scale, beaker, 30 ml spray bottle, cosmetic oils.
Top: lavender 0.55 g, mandarin 0.65 g, blackcurrant 0.25 g, petitgrain 0.35 g.
Heart: lavender absolute 0.95 g, orange blossom 0.95 g, jasmine 0.50 g.
Base: musk 0.65 g, vanilla 0.65 g, cedarwood 0.25 g, ambergris accord 0.25 g.
Perfumer's alcohol 24.00 g (oils 6.00 g).
Tare beaker; weigh base, heart, top, stir 1 min. Cover, rest 24 h.
Add alcohol in 3 pours, stir, funnel into bottle, label/date.
Macerate cool/dark 3-4 weeks, shake twice weekly, paper-test weekly; rest 48 h.
Patch-test 1 spray inside elbow, wait 24 h; stop if red/itchy. Keep from flame/eyes; obey supplier limits.
"""

# Grams in recipe order: top (4) + heart (3) + base (4), then alcohol.
GRAMS = [0.55, 0.65, 0.25, 0.35,
         0.95, 0.95, 0.50,
         0.65, 0.65, 0.25, 0.25,
         24.00]

# All eleven public notes must be named in the entry text.
NOTES = ["lavender", "mandarin", "blackcurrant", "petitgrain",
         "orange blossom", "jasmine",
         "musk", "vanilla", "cedarwood", "ambergris"]


def main() -> None:
    # Kit gate is 1-800; keep a margin of at least 5 on chars AND bytes.
    assert 1 <= len(RECIPE) <= 795, len(RECIPE)
    assert 1 <= len(RECIPE.encode("utf-8")) <= 795
    assert abs(sum(GRAMS) - 30.00) < 1e-9, sum(GRAMS)
    assert abs(sum(GRAMS[:-1]) - 6.00) < 1e-9  # 20% concentrate
    lowered = RECIPE.lower()
    for note in NOTES:
        assert note in lowered, note
    assert lowered.count("lavender") >= 2  # top and heart
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
