"""One-line recipe for the perfect grilled cheese sandwich.

Writes the recipe as a single UTF-8 line (186 characters, within the
200-character gate) to entry.txt inside the output directory named by
$MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

RECIPE = (
    "Mayo the outsides of sourdough, fill with grated sharp cheddar and "
    "Gruyère, griddle low 4 minutes a side under a lid, then tap: if it "
    "knocks hollow, it's crisp outside and molten within."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
