#!/usr/bin/env python3
"""Write the winning inspired-by Libre kitchen-perfumery recipe (v4)."""

import os
from pathlib import Path

ENTRY = """Kitchen table, Sunday: Libre-inspired spray, 30.00 g, 20% oils (original,
not YSL's formula); lavender + orange blossom lead.
Top: lavender 0.60 g, mandarin 0.55 g, blackcurrant 0.20 g, petitgrain 0.35 g.
Heart: lavender absolute 0.95 g, orange blossom 0.95 g, jasmine 0.45 g.
Base: musk 0.65 g, vanilla 0.60 g, cedarwood 0.35 g, ambergris accord 0.35 g.
Perfumer's alcohol 24.00 g; oils 6.00 g; total 30.00 g.
Tare beaker on 0.01 g scale; weigh base, heart, top, cosmetic oils; stir
60 seconds; cover 12 hours. Add alcohol in 3 pours; funnel into 30 ml
bottle, label/date.
Macerate cool/dark 4 weeks, shake twice weekly. Week-2 blotter: citrus
bites? Wait - it softens by week 4. Rest 48 hours.
Patch-test inside elbow 24 hours; stop if red/itchy. Keep from flame/eyes;
obey supplier limits."""


def check_entry() -> None:
    """Guard the 800 gate and the hand-checked gram total against edits."""
    top = 0.60 + 0.55 + 0.20 + 0.35
    heart = 0.95 + 0.95 + 0.45
    base = 0.65 + 0.60 + 0.35 + 0.35
    assert abs(top + heart + base - 6.00) < 1e-9
    assert abs(top + heart + base + 24.00 - 30.00) < 1e-9
    assert 1 <= len(ENTRY) <= 795
    assert len(ENTRY.encode("utf-8")) <= 795


def main() -> None:
    check_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
