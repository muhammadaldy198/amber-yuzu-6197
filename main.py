"""Write the one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Simmer 2 chicken thighs, 5g kombu 40 min, whisk 1 tbsp shio tare, "
    "1 tsp yuzu kosho into 350ml broth, add 90-sec noodles, shredded meat, "
    "6.5-min egg, scallions: garlic chips shatter last."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert "shatter" in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
