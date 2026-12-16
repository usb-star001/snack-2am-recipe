"""Crispy-Cheese Egg on Toast.

Entry for "The 2 AM Three-Ingredient Snack Recipe Contest" on make.fun.
Writes the recipe, deterministically, to /output/entry.txt.
"""

import os

RECIPE = (
    "Crispy-Cheese Egg on Toast - 6 minutes, 1 pan\n"
    "Exactly 3 ingredients: 1 slice bread (30 g); 1 egg (50 g); "
    "40 g shredded cheddar.\n"
    "1. Toast the bread in a toaster, 2 minutes. Plate it.\n"
    "2. Dry nonstick pan on medium heat. Scatter the cheddar in a 12 cm "
    "circle. Cook 90 seconds, until bubbling, lacy gold at the edges - "
    "the cheese fries itself, no oil needed.\n"
    "3. Crack the egg onto the middle of the cheese. Cover with a lid. "
    "Cook 2 minutes, until the white is set and the yolk still runny.\n"
    "4. Slide it onto the toast. Rest 30 seconds. Eat: crisp salty cheese "
    "skirt, runny yolk soaking the toast.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
