"""Write the DIY perfume recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Coco Mademoiselle-inspired DIY perfume (30 ml): Add to a dark spray "
    "bottle 21 ml perfumer's alcohol, then 3 ml Sicilian orange + bergamot "
    "blend (2:1), 3 ml May rose + jasmine (1:1), 1 ml lychee, 1.5 ml "
    "patchouli, 0.5 ml vetiver, 0.5 ml vanilla, and 1.5 ml white musk "
    "fragrance oils. Cap, shake 30 seconds, macerate 14 days in a cool "
    "dark place, shaking daily. Chill 24 hours, coffee-filter into a clean "
    "atomizer, rest 48 hours. Patch-test on inner elbow; wait 24 hours and "
    "stop if irritated. Spray pulse points; reapply after 4-6 hours."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
