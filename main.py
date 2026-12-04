"""Fridge Raid Breakfast entry: writes one recipe to /output/entry.txt."""

import os

RECIPE = """Crispy Oat-Egg Pancake, Spicy Yogurt on Top (10 min, serves 1)
Crisp lacy edges, soft cheesy middle, cool tangy heat on top.
Ingredients: 3 eggs; 50g oats; 150g Greek yogurt; 80g frozen peas; 20g grated cheddar; 1 tbsp oil; 1 tsp soy sauce; 1/2 tsp garlic powder; 1/2 tsp chilli flakes; 1/4 tsp each salt, black pepper.
1. Whisk eggs, oats, half the yogurt, cheddar, soy, garlic, half the chilli, salt, pepper. Rest 2 min; oats soften to thick porridge.
2. Meanwhile heat oil in a non-stick pan, medium-high. Fry peas 2 min, spread out, until thawed and their water sizzles off.
3. Pour batter over peas, spread to edges, drop to medium. Cook 4 min untouched till edges are golden-crisp, top nearly set.
4. Slide onto a plate, flip back into pan, cook 1-2 min till centre just sets.
5. Stir rest of yogurt with rest of chilli, pinch of salt. Spoon over hot pancake, cut in wedges, eat from pan.
Protein ~46g/serving: eggs 18g + yogurt 15g + oats 6g + cheddar 5g + peas 4g.
"""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
