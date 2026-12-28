"""One-line recipe for the perfect grilled cheese sandwich.

Rebuild: writes the recipe as a single UTF-8 line (195 characters,
within the 200-character gate) to entry.txt inside the output
directory named by $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# Title: The Cheese Tax

RECIPE = (
    "Mayo 2 sourdough slices, stack 60g cheddar + 40g Gruyère, "
    "griddle 150°C, 90 seconds a side; pull a 30cm strand until it "
    "snaps onto Rudi's chin, over his signed 'cheese can't stretch' "
    "note: taxed."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
