"""Build one short iced matcha latte recipe and write it out.

The grader runs this as `python3 -P -s main.py` and expects a single
UTF-8 text at MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os

MATCHA_G = 2
WATER_G = 30
MILK_G = 150
HONEY_G = 10

STEPS = [
    "Iced matcha latte, one glass.",
    "Whisk {m} g ceremonial matcha with {w} g water at 80\u00b0C until "
    "smooth and frothy.".format(m=MATCHA_G, w=WATER_G),
    "Fill a glass with ice, pour in {k} g cold milk, then pour the "
    "matcha slowly over the back of a spoon so it settles in a green "
    "layer on top.".format(k=MILK_G),
    "Stir in {h} g honey.".format(h=HONEY_G),
    "Tip: water over 85\u00b0C makes matcha bitter \u2014 keep it at "
    "75-80\u00b0C and the green stays bright.",
]


def build_recipe():
    return "\n".join(STEPS)


def write_entry(text):
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(text)


if __name__ == "__main__":
    write_entry(build_recipe())
