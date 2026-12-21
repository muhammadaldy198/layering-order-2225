"""Black Opium layering-order build, 2026-12-21 22:25 WIB.

Live research 2026-12-21: fragranote (updated 42d ago) base
first, heart, top, strip after each addition, rest 2-6 weeks,
chill-filter; theperfumeryguide pyramid top 15-30m heart 3-5h
base 6-12h, EdP 15-20%. Calibration 733147-791137.
"""

import os

# Separate-turn revision: build sequence is the mechanism.
RECIPE = (
    "Layering Order: Midnight Coffee Vanilla, one small spray bottle from a 100g whole-gram batch, built base-first.\n"
    "Step 1 BASE in the bottle: vanilla absolute 5g, coffee absolute 2g, patchouli oil 1g, cedarwood oil 1g; strip must read warm vanilla-coffee at 30 minutes.\n"
    "Step 2 HEART: jasmine absolute 3g, orange blossom absolute 3g; strip at 10 minutes must lift floral over coffee, never soap.\n"
    "Step 3 TOP last: pear fragrance oil 2g, pink pepper oil 1g; strip at 5 minutes must sparkle, then settle by 30 minutes.\n"
    "Invariant: concentrate exactly 18g plus perfumer's alcohol 82g = 100g, 18% EdP, whole grams only. Seal dark, macerate 28 days, swirl weekly; paper test day 7 and day 21 must match before bottling. Chill 24 hours, cold-filter, leave sediment.\n"
    "Fix ladder one slot only: floral weak moves 1g vanilla to jasmine next batch; coffee loud moves 1g coffee to orange blossom. Patch test 24 hours; keep from flame, eyes and broken skin; obey supplier limits. Two sprays last the evening."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
