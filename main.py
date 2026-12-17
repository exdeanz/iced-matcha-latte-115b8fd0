"""Iced matcha latte recipe in grams — writes entry.txt.

The recipe is a single template filled from measured amounts, so the
quantities live in one place and the text stays byte-stable run to run.
"""

import os
from pathlib import Path

# Measured amounts for one glass. Mass in grams, water in Celsius.
MATCHA_G = 2
WATER_G = 30
WATER_C = 80
MILK_G = 150
HONEY_G = 10
TIP_LOW_C = 75
TIP_HIGH_C = 80
TIP_BITTER_C = 85

TEMPLATE = (
    "Iced matcha latte, one glass.\n"
    "Whisk {matcha} g ceremonial matcha, {water} g water at {temp}°C "
    "and {honey} g honey until smooth and frothy.\n"
    "Fill a glass with ice, pour in {milk} g cold milk, then pour the matcha "
    "slowly over the back of a spoon so it settles in a green layer on top.\n"
    "Tip: water over {bitter}°C makes matcha bitter — keep it at "
    "{low}-{high}°C and the green stays bright.\n"
)


def build_recipe() -> str:
    amounts = {
        "matcha": MATCHA_G,
        "water": WATER_G,
        "temp": WATER_C,
        "honey": HONEY_G,
        "milk": MILK_G,
        "bitter": TIP_BITTER_C,
        "low": TIP_LOW_C,
        "high": TIP_HIGH_C,
    }
    return TEMPLATE.format(**amounts)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
