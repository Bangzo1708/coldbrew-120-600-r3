"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short, repeatable cold brew concentrate recipe (max 180
characters) to /output/entry.txt.
"""

RECIPE = (
    "120g coarse coffee (raw-sugar size)+600g room-temp water (1:5). "
    "Stir once, cover 16h. Paper-filter; never squeeze grounds (bitter). "
    "Mix 1:2 concentrate:water over ice; fridge 7d."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
