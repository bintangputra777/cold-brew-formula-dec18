"""Writes the cold brew concentrate formula (max 180 chars) to /output/entry.txt."""

import os

LINE = (
    "120g coarse coffee (sea-salt grind) + 600g cold water; stir, cover, "
    "steep 14h at room temp; filter without squeezing grounds (bitterness); "
    "serve 1:1 with water/milk over ice."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
