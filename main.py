#!/usr/bin/env python3
"""Writes one upgraded instant-noodle recipe to /output/entry.txt.

Stdlib only, no network. The recipe text lives in RECIPE below.
"""

import os

RECIPE = (
    "Base: 1 pack chicken instant noodles, sachet included.\n"
    "Broth: 1 tbsp miso, 1 tbsp peanut butter, 1 tsp soy, "
    "1 tsp rice vinegar, 1/2 tsp chilli, juice of 1/2 lime.\n"
    "Protein: 80 g sliced chicken. Veg: 60 g mushrooms, 40 g spinach, 1 spring onion. "
    "Egg: 1 large egg. Toppings: 1 tsp sesame oil, 1 tsp sesame seeds, 1 tbsp crispy garlic.\n"
    "1. Boil 500 ml water on high; add noodles, 2 min. "
    "2. Medium: stir in sachet, miso, peanut butter, 30 sec. "
    "3. Add chicken, mushrooms; simmer 3 min. "
    "4. Slide in egg, cover, poach on low 3 min for a jammy yolk. "
    "5. Off heat, add spinach, soy, vinegar, chilli, lime. "
    "6. Bowl up; top with onion, oil, seeds, garlic.\n"
    "Variations: (a) Veggie: 100 g tofu for chicken + 1 tsp curry paste. "
    "(b) Breakfast: soft-boiled egg, 30 g bacon, pinch smoked paprika.\n"
    "Tips: (1) Noodles 2 min only; they finish in broth and stay springy. "
    "(2) Whisk miso and peanut butter into hot broth first for a silky soup. "
    "(3) Lime and vinegar last, off heat, to keep the acid bright."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
