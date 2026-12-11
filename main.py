"""The 3-Ingredient Home Recipe That Tastes Expensive — one line, <=160 chars.

Candidates drafted and weighed on appetite, specificity, cookability,
ordinary cheap ingredients, and a fine-dining result:

1. Spaghetti, butter, lemon tossed off the heat in nut-brown butter with
   starchy pasta water until glossy, finished with lemon zest.
   Lovely, but the most obvious brown-butter pasta in the field, and the
   pasta water risks reading as a sneaky fourth ingredient.
2. Mushrooms torn and seared untouched in a dry smoking pan, foaming
   butter, piled on charred sourdough. Dark and meaty, but toast reads
   more like a snack than a restaurant plate tonight.
3. A cabbage wedge charred hard, basted in brown butter with lemon.
   Trendy fine dining and very cheap, yet cabbage divides appetites.
4. Chicken thighs, butter, lemon (chosen). Thighs are the cheapest cut
   and the most craveable: starting skin-down in a cold pan renders the
   fat slowly so the skin turns glass-crisp without any oil, twelve
   untouched minutes is an exact, cookable trick anyone can copy, a
   one-minute flip and a rest keep the meat juicy, and spooning foaming
   brown-butter lemon over the top is the Paris-bistro pan-sauce finish.
   Exactly three named ingredients — no salt, oil, or water smuggled in
   as a fourth — and every word is either an ingredient, a timed step,
   or a texture you can almost hear crackle.
"""

import os

ENTRY = (
    "Chicken thighs, butter, lemon: skin-down in cold pan, untouched "
    "12 min till glass-crisp; flip 1 min, rest, spoon over foaming "
    "brown-butter lemon — Paris bistro."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    path = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
