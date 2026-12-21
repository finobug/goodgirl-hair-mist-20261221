#!/usr/bin/env python3
"""Good Girl-inspired hair perfume mist recipe, 30g at 5 percent fragrance,
with grams, maceration, curing and patch-test safety.
Python standard library only; writes /output/entry.txt."""
import os

TEXT = """Good Girl-inspired hair perfume mist (not an exact dupe), 30g at 5% fragrance.
Fragrance oils: almond 0.15g, coffee 0.20g, tuberose 0.35g, jasmine sambac 0.30g, tonka bean 0.25g, cacao 0.10g, vanilla 0.15g (1.50g total). Carrier: perfumer's alcohol 28.50g.
1) In a clean glass bottle, add the seven oils, swirl gently, cap and rest 48 hours in the dark so the floral heart and gourmand base marry.
2) Pour in the alcohol slowly, cap, shake 30 seconds. Macerate 7 days in a cool dark cupboard, shaking once daily; cure 3 more days before first use (10 days total).
3) Patch-test one spray on the inner elbow; wait 24 hours and stop if red, itchy or burning. Mist 2-3 sprays onto dry hair ends only, not scalp or face; keep from eyes, heat and flame. Use cosmetic-grade oils and obey each supplier's IFRA leave-on limit—scale all seven down proportionally if any limit is lower. Label with the date and shake before use. To avoid drying, spray a brush, then brush through the ends."""


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
