"""One-line recipe for the perfect grilled cheese sandwich.

Writes the single-sentence entry to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Spread 8g mayo outside two 15mm sourdough slices, fill 45g grated "
    "cheddar + 25g mozzarella, cook low at 140°C 3 min per side, then set "
    "it on 10g pan-sprinkled cheddar 30 seconds for a lacy skirt."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, limit is 200"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
