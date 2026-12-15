# one-formula-01 entry (Python 3.13, standard library only).
#
# Writes one reusable AI image formula to /output/entry.txt: a named
# character whose face, style and light stay locked across scenes,
# a prompt template with fill-in slots, that same character in three
# scenes, and a checklist for catching likeness drift. The gate
# takes UTF-8 text of 1 to 1000 characters, so every line has to
# earn its place and the text is written with no trailing line end.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# Design choices that make the lock actually hold:
# - Face anchors are asymmetric, countable facts (a mole, a chipped
#   tooth, one grey streak), not adjectives like "beautiful", which
#   every model re-rolls.
# - The lock block is pasted verbatim; only the bracketed slots
#   change between scenes. Rewording the lock is how drift starts.
# - Light is specified by direction, colour temperature and palette,
#   so "golden hour" cannot wander into noon or neon.

import os
from pathlib import Path

FORMULA = """ONE FORMULA, SAME FACE: MARA
FACE LOCK (paste verbatim, never reword): Mara, 34, oval face, strong jaw, deep-set green eyes, straight dark brows, mole on left cheek, chipped front tooth, chin-length black bob, one grey streak at right temple.
STYLE+LIGHT LOCK: muted film photo, 85mm, soft window light from camera-left, 4300K, teal-and-amber palette, gentle grain, no beauty filter.
TEMPLATE: [FACE LOCK] + [STYLE+LIGHT LOCK], wearing [WARDROBE], in [PLACE], [ACTION], [close/medium/wide shot]. Same seed family; change only bracketed slots.
1: rust-red coat, rainy Lisbon tram, gazing out the window, medium.
2: cream linen shirt, sunlit Lisbon bakery, laughing at the counter, close.
3: navy work jacket, Lisbon rooftop at dusk, holding a paper map, wide.
CHECK: mole left + grey streak right present? tooth, jaw, brows unchanged? light from camera-left, ~4300K? palette still teal/amber? Any 'no' = drift: regenerate, never edit the lock."""


def main() -> None:
    # Fail loudly in development rather than ship an invalid entry:
    # the sealed gate only accepts 1..1000 characters.
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
