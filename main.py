#!/usr/bin/env python3
"""Midnight Toast: Burnt-Honey Crackle Toast.

Writes one toast recipe (one slice of bread, four pantry ingredients) to
/output/entry.txt. Stdlib only.

The recipe is the critique-pick of 7 candidates (4 from DeepSeek in brutal
mode, 3 self-authored): a sourdough slice whose sugared face is caramelised
in a dry pan until it crackles amber — a creme-brulee crackle on toast — then
finished with honey and cinnamon. See CANDIDATES.md for the full field.
"""

import os

RECIPE = (
    "Sourdough, 1 thick slice. 1 tbsp butter, 1 tsp honey, 1 tsp sugar, "
    "a pinch of cinnamon. Butter both sides. Press the sugar into one face "
    "and lay it sugar-down in a hot dry pan -- don't walk away, it goes "
    "from amber to burnt in seconds -- until it crackles amber, "
    "60 seconds. Flip, drizzle the honey, dust the cinnamon. Eat it standing "
    "over the sink while the crust snaps like glass."
)

def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 600, f"recipe is {len(text)} chars, must be 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
