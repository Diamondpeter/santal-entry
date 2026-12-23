# Santal 33 at the Kitchen Table — writes the recipe text to /output/entry.txt
import os

RECIPE = """Santal 33, Kitchen-Table Version (100 g batch)

Weigh into a clean glass bottle:
- Perfumer's alcohol: 80.0 g
- Sandalwood oil: 5.0 g
- Cedarwood oil (Atlas): 3.0 g
- Ambrox, 10% in DPG: 3.0 g
- Cypriol (papyrus) oil: 2.0 g
- Orris/iris butter, 10% in DPG: 2.0 g
- Violet leaf absolute, 10% in DPG: 1.5 g
- Leather accord: 1.5 g
- Cardamom oil: 1.0 g
- DPG: 1.0 g
Total: 100.0 g. Sandalwood leads; iris and violet powder the heart; leather and papyrus give the dry, smoky edge; cardamom is just the opening sparkle, so keep it small.

Cap and swirl gently until clear. Label with the date. Macerate in a cool, dark cupboard for 4 weeks, swirling weekly; the alcohol edge softens and the woods round out. Rest one more week, filter through a coffee filter if cloudy, and bottle.

Safety: patch-test first — dab a little on your inner forearm, wait 24 hours, and use widely only if there is no redness or itching. Keep away from eyes, flames and children; stop if irritation occurs."""


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
