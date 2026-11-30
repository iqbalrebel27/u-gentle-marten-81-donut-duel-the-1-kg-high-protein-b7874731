"""Donut Duel entry: write the 1 kg high-protein donut recipe to entry.txt.

The recipe lives in recipe.md next to this script and is the single source
of truth; this script only copies it (stripped of surrounding whitespace)
into $OUTPUT_DIR/entry.txt (default /output), so the submitted text is
always exactly the recipe as written.

Recipe outline: an enriched dough from 1 kg high-protein flour (60%
hydration, 1.1% yeast, 1.2% salt, 12% sugar, 8% butter), proofed and fried
at 170°C, finished with two toppings and three no-fail tips.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    # recipe.md is the single source of truth; strip only outer whitespace
    # so the entry text matches the recipe exactly, character for character.
    recipe = (HERE / "recipe.md").read_text(encoding="utf-8").strip()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(recipe, encoding="utf-8")


if __name__ == "__main__":
    main()
