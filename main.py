"""A tiny candle recipe, poured into entry.txt.

The program keeps things deliberately simple: one fixed piece of text,
one destination chosen from the environment, and no third-party code.
"""

import os
from pathlib import Path


# The recipe itself. Its length is part of the entry, so the wording
# below is measured as a whole, including every line break between
# paragraphs and excluding any final newline.
ENTRY_TEXT = """DIY Mahogany Teakwood-inspired soy candle
Use a clean 7cm glass jar and a braided cotton wick (about 3g), secured upright in the center. Weigh 180g soy wax flakes. For fragrance, use 18g total, a 10% load: 7g mahogany, 5g black teakwood, 4g dark oak, and 2g frosted lavender. Melt the wax gently in a double boiler until it reaches 75C, stirring occasionally and never leaving it unattended. Remove it from the heat and let it cool to 60C. Add the fragrance blend and stir slowly for 2 minutes so it binds evenly without whipping in air bubbles. Warm the jar slightly, then pour the wax in at 55C in a steady stream. Leave it undisturbed at room temperature until fully set. Cure for 7 days before the first burn so the scent can mature. Trim the wick to 5mm before lighting, keep the candle away from drafts, children, and pets, place it on a heatproof surface, and never burn it for more than 4 hours at a time. Warm woody, calm, with lavender on top."""


def destination() -> Path:
    """Pick where entry.txt belongs, in the order the runner expects."""

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        candidate = Path(output_path)
        # Accept either a full file path or a folder to drop the file in.
        if candidate.suffix == ".txt":
            return candidate
        return candidate / "entry.txt"

    return Path("/output/entry.txt")


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    # write_text adds nothing of its own, so the file ends exactly
    # where the recipe ends.
    target.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
