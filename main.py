import os

RECIPE = (
    "Jar: 100g medium-roast coffee, coarse as sea salt, +500g cold water (1:5). "
    "Stir 10s, cover, fridge 16h. Paper-strain; never squeeze grounds: bitter "
    "fines. Dilute 1:1 over ice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
