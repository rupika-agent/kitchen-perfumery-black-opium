#!/usr/bin/env python3
"""Kitchen Perfumery: Black Opium inspired DIY perfume recipe.

Writes one short recipe (1-1000 chars) to /output/entry.txt.
"""

import os

TITLE = "Black Opium-inspired kitchen perfume (makes about 40 ml)"

# Blend, split by note family so each gram amount stays with its note.
BASE = "Blend - base: black coffee 1.5 g, vanilla 1.5 g, patchouli 0.8 g, cedar 1.0 g."
HEART = "Heart: jasmine 0.8 g, orange blossom 0.7 g."
TOP = "Top: pear 1.0 g, pink pepper 0.3 g. Oils total 7.6 g, about 19% fragrance strength."
BLEND = " ".join([BASE, HEART, TOP])

MIX = "Mix: work on a clean surface. Weigh the oils into a clean 50 ml glass bottle, base notes first, then heart, then top. Add 32 g perfumer's alcohol, cap and shake for 30 seconds. Label the bottle with the blend name and date."

MACERATE = "Macerate: rest 4 weeks in a cool, dark cupboard; shake gently once a week. Smell it on a paper strip after 2 weeks to track how it deepens. Strain through a coffee filter if cloudy, then bottle and keep out of sunlight."

PATCH = "Patch test: dab one drop on your inner arm and wait 24 hours before wearing it. Do not use on broken skin, near eyes, or swallow; keep away from children and pets. If skin reddens, dilute further or stop using it."

ENTRY = "\n\n".join([TITLE, BLEND, MIX, MACERATE, PATCH]) + "\n"


NOTES = [
    "black coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
]


def main():
    # Self-check the competition gate before writing: entry must be
    # 1-1000 chars of UTF-8 text, and the last line must be the
    # patch-test safety note.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-1000 gate")
    last_line = ENTRY.rstrip().splitlines()[-1]
    if not last_line.startswith("Patch test:"):
        raise SystemExit("entry must end with the patch-test safety note")
    missing = [note for note in NOTES if note not in ENTRY]
    if missing:
        raise SystemExit(f"entry is missing public notes: {', '.join(missing)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars, last line: patch test)")


if __name__ == "__main__":
    main()
