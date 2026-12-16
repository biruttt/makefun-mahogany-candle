#!/usr/bin/env python3
"""Kitchen Candle: an original inspired-by Mahogany Teakwood DIY recipe.

Writes one text entry (max 1000 characters, UTF-8, no trailing newline)
to OUTPUT_PATH, else MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt.
The recipe is built only from public scent notes: rich mahogany, black
teakwood, dark oak, and frosted lavender. It is not a proprietary formula.
"""

import os
from pathlib import Path

# Fragrance split check: 7g + 5g + 4g + 2g = 18g = 10% of the 180g wax.


def build_entry() -> str:
    """Compose the candle recipe text, keeping it under 1000 characters."""
    lines = [
        "Kitchen Candle: Inspired-by Mahogany Teakwood (original DIY recipe)",
        "Built only from public notes: rich mahogany, black teakwood,",
        "dark oak, frosted lavender. Not a proprietary formula.",
        "",
        "Batch (one 7cm jar): 180g soy wax flakes.",
        "Fragrance load 18g (10% of wax): rich mahogany oil 7g,",
        "black teakwood oil 5g, dark oak oil 4g, frosted lavender oil 2g.",
        "Wick: cotton braided wick, about 3g, sized for a 7cm jar,",
        "centered and held taut with a wick sticker and clothespin.",
        "",
        "Melt: heat wax in a double boiler to 75C, stirring gently.",
        "Mix: cool to 60C, add all 18g fragrance, stir 2 minutes",
        "so the oils bind evenly into the wax.",
        "Pour: at 55C pour slowly into the warmed jar, tap out bubbles,",
        "leave undisturbed until fully set and opaque.",
        "Curing: rest 7 days before first burn for a fuller scent throw.",
        "",
        "Burn safety: never burn more than 4 hours at a time; keep the",
        "flame away from curtains, drafts, children, and pets, and trim",
        "the wick to 5mm before each relight.",
    ]
    return "\n".join(lines)


def resolve_output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = build_entry()
    assert len(text) <= 1000, f"entry too long: {len(text)} chars"
    assert not text.endswith("\n"), "entry must not end with a newline"
    target = resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
