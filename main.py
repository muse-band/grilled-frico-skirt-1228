import os

LINE = (
    "Butter two 15g sourdough slices outside, fill 40g sharp cheddar + 20g Gruy\u00e8re (2:1), "
    "griddle 150\u00b0C 3 min/side under a lid, then fry 10g grated cheddar under it 60s "
    "for a frico skirt."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
