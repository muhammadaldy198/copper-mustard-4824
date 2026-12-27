"""Write the one-line grilled cheese recipe to /output/entry.txt.

Pure standard library, deterministic, no network.
"""

import os

LINE = (
    "Butter two ½-inch sourdough slices, toast inner faces 1min, spread "
    "10g mustard butter, layer 60g grated Gruyère, 20g cold pickle, 40g "
    "cheddar, cook low 3min a side till the bite shatters."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert LINE.count(".") == 1
    assert LINE.isprintable()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
