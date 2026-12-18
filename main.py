"""Kitchen Perfumery entry: writes one beginner recipe to /output/entry.txt.

Original small-batch formula inspired only by the publicly known notes of
Black Opium: black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar. Standard library only.
"""

import os

RECIPE = """Black Opium-inspired perfume, 30g batch (about 30ml)
Weigh (0.1g scale): perfumer's alcohol 96% 25.6g; vanilla absolute 1.2g; coffee absolute 0.8g; jasmine absolute 0.5g; orange blossom absolute 0.5g; pear accord oil 0.5g; patchouli oil 0.4g; cedarwood oil 0.3g; pink pepper oil 0.2g. Total 30.0g.
1) In a clean glass bottle, add alcohol, then vanilla and coffee; swirl until dissolved/dispersed.
2) Add patchouli and cedar, then jasmine and orange blossom, then pear and pink pepper last. Cap, shake 1 minute.
3) Macerate in a dark cupboard 14 days, shaking gently daily the first week. If cloudy, rest 2 days, paper-filter into a spray bottle. Cure 7 more days before wearing.
Safety: flammable - keep from flame/heat, ventilate, label/date. Follow each supplier's skin-use/IFRA limit; if lower, dilute with more alcohol. Patch-test a dab inside the elbow, wait 24 hours; do not use if red, itchy or burning. Avoid eyes and broken/irritated skin; do not ingest."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
