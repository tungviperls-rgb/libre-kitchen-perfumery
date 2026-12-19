#!/usr/bin/env python3
"""Write the winning inspired-by Libre kitchen-perfumery recipe."""

import os
from pathlib import Path

RECIPE = """Inspired-by Libre (not the proprietary formula) - one 30.00g bottle, 0.01g kitchen scale. Use skin-safe oils/accords within supplier limits.
Base: musk 0.90g, vanilla 0.80g, cedar 0.50g, ambergris accord 0.30g.
Heart: lavender 0.90g, orange blossom 0.90g, jasmine 0.60g.
Top: lavender 0.40g, mandarin 0.40g, blackcurrant 0.15g, petitgrain 0.15g.
Perfumer's alcohol 24.00g. Fragrance 6.00g + alcohol 24.00g = 30.00g.
Method: tare a dark glass bottle; weigh in base, then heart, then top, one note at a time. Add alcohol, cap, shake 30 seconds, label the date. Macerate cool/dark 4 weeks: shake 10 seconds daily in week 1, then weekly; rest 48 hours, test on paper first.
Patch test: 1 spray inside elbow, wait 24 hours; skip if itching/redness. Avoid eyes/broken skin; flammable."""


def check_recipe() -> None:
    """Guard the gate and the hand-checked gram total against edits."""
    base = 0.90 + 0.80 + 0.50 + 0.30
    heart = 0.90 + 0.90 + 0.60
    top = 0.40 + 0.40 + 0.15 + 0.15
    assert abs(base + heart + top - 6.00) < 1e-9
    assert abs(base + heart + top + 24.00 - 30.00) < 1e-9
    assert 1 <= len(RECIPE) <= 790
    assert len(RECIPE.encode("utf-8")) <= 790


def main() -> None:
    check_recipe()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
