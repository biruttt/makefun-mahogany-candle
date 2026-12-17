#!/usr/bin/env python3
"""Kitchen candle recipe emitter for a make.fun entry.

The recipe below is an original DIY formulation inspired by publicly
described scent notes. It is assembled from short typed fragments so
the output text stays exact and reproducible on every run.
"""

import os
from pathlib import Path


def recipe_lines():
    """Return the recipe as a list of lines, blanks included."""
    title = "Kitchen Candle: Inspired-by Mahogany Teakwood (original DIY recipe)"
    notes_a = "Built only from public notes: rich mahogany, black teakwood,"
    notes_b = "dark oak, frosted lavender. Not a proprietary formula."
    batch = "Batch (one 7cm jar): 180g soy wax flakes."
    load_a = "Fragrance load 18g (10% of wax): rich mahogany oil 7g,"
    load_b = "black teakwood oil 5g, dark oak oil 4g, frosted lavender oil 2g."
    wick_a = "Wick: cotton braided wick, about 3g, sized for a 7cm jar,"
    wick_b = "centered and held taut with a wick sticker and clothespin."
    melt = "Melt: heat wax in a double boiler to 75C, stirring gently."
    mix_a = "Mix: cool to 60C, add all 18g fragrance, stir 2 minutes"
    mix_b = "so the oils bind evenly into the wax."
    pour_a = "Pour: at 55C pour slowly into the warmed jar, tap out bubbles,"
    pour_b = "leave undisturbed until fully set and opaque."
    curing = "Curing: rest 7 days before first burn for a fuller scent throw."
    safety_a = "Burn safety: never burn more than 4 hours at a time; keep the"
    safety_b = "flame away from curtains, drafts, children, and pets, and trim"
    safety_c = "the wick to 5mm before each relight."
    return [
        title,
        notes_a,
        notes_b,
        "",
        batch,
        load_a,
        load_b,
        wick_a,
        wick_b,
        "",
        melt,
        mix_a,
        mix_b,
        pour_a,
        pour_b,
        curing,
        "",
        safety_a,
        safety_b,
        safety_c,
    ]


def build_text():
    """Join the lines with single newlines and no trailing newline."""
    return "\n".join(recipe_lines())


def destination():
    """Pick the output file from the environment, with fallbacks.

    Priority: $MAKEFUN_OUTPUT_DIR/entry.txt first, then $OUTPUT_PATH,
    and finally /output/entry.txt.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    return Path("/output/entry.txt")


def main():
    # Write exactly once; no trailing newline is added on purpose.
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
