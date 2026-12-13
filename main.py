#!/usr/bin/env python3
"""A beginner DIY perfume inspired by a citrus-rose classic.

Writes a short multi-line recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic.
The recipe is an original inspired-by blend, not a commercial formula.
"""

import os

RECIPE = """Citrus Rose After Hours - a homemade perfume inspired by Coco Mademoiselle
This is my own beginner blend in that spirit, not the commercial formula.

Makes about 10 ml. You need a clean dark-glass spray bottle, a small funnel,
droppers, and 8.5 ml perfumer's alcohol (or plain high-proof vodka).

Top notes: 6 drops Sicilian (sweet) orange oil, 4 drops bergaptene-free
bergamot oil.
Heart notes: 5 drops May rose oil, 4 drops jasmine oil, 3 drops cosmetic-grade
lychee fragrance oil.
Base notes: 3 drops patchouli oil, 2 drops vetiver oil, 2 drops vanilla
oleoresin or extract, 1 drop cosmetic-grade white musk fragrance oil.

Method: Add the base oils to the bottle first, then the heart, then the top,
swirling gently between layers. Pour in
the alcohol through the funnel, cap tightly, and shake for thirty seconds.
Rest it in a cool, dark cupboard for two weeks, shaking once a day during the
first week; the sharp citrus softens and the rose and patchouli settle in.
Test on a paper strip before wearing, and start with one light spray.

Substitutions: grapefruit for orange, geranium for rose, ylang-ylang for
jasmine, or cedarwood for vetiver. Skip the lychee if unavailable and add one
extra drop of jasmine instead.

Safety: Patch-test on your inner elbow and wait 24 hours before regular use.
Keep away from eyes, broken skin, children, and flames; do not ingest. Stop
using it if irritation occurs, and use only skin-safe, cosmetic-grade oils.
"""


def main() -> None:
    words = len(RECIPE.split())
    assert 180 <= words <= 260, f"recipe should be 180-260 words, got {words}"
    for note in ("orange", "bergamot", "rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "white musk"):
        assert note in RECIPE.lower(), f"missing note: {note}"
    assert "not the commercial formula" in RECIPE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
