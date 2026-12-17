import os

LINE = """MIDNIGHT PEANUT NOODLES (1 serving, 10 min)
Ingredients: 100g spaghetti; 2 tbsp peanut butter; 1 tbsp soy sauce; 1 tsp vinegar; 1 tsp sugar; 1/2 tsp chili flakes; 1/2 tsp garlic powder; 3-4 tbsp hot noodle water; optional canned tuna or frozen peas.
1. Boil noodles in salted water until just tender. Save a mug of cooking water, then drain.
2. In your bowl, whisk peanut butter, soy sauce, vinegar, sugar, chili, and garlic powder.
3. Whisk in hot noodle water 1 tbsp at a time until glossy and pourable, like warm honey.
4. Toss noodles through the sauce until every strand shines. Add tuna or peas if using.
5. Taste and adjust: soy for salt, vinegar for brightness, sugar to soften.
Pro tip: Starchy noodle water emulsifies the sauce so it clings instead of clumping."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
