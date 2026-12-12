"""Donut Duel entry: lemon ricotta drop donuts.

Writes the recipe text to entry.txt inside $MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY_TEXT = (
    "Lemon Ricotta Drop Donuts (makes 18). Whisk 250g ricotta, 2 eggs, "
    "60g sugar, zest of 1 lemon, 1 tsp vanilla, 1/4 tsp salt until smooth. "
    "Fold in 180g plain flour + 2 tsp baking powder just until no dry "
    "streaks - do not overmix. Heat 1 litre neutral oil to 170C in a deep "
    "pot (a drop of batter should sizzle and float in 5 seconds). Drop "
    "heaped tablespoons of batter, 6 at a time, fry 2-3 minutes turning "
    "once until deep golden. Drain 30 seconds on paper, then roll warm in "
    "80g sugar mixed with zest of 1/2 lemon. No proofing, no rolling, no "
    "cutting: batter to plate in 15 minutes, crisp shell, pillowy centre. "
    "Eat within the hour."
)


def write_entry(text):
    """Write the recipe to entry.txt under $MAKEFUN_OUTPUT_DIR only."""
    assert 1 <= len(text) <= 1000, "entry text outside the 1-1000 gate"
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main():
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
