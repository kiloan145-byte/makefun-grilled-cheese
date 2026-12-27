"""One-line recipe for the perfect grilled cheese sandwich.

Rebuild "The Cheese Tax": writes the recipe as a single UTF-8 line
(183 characters, within the 200-character gate) to entry.txt inside the
output directory named by $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# Title: The Cheese Tax

RECIPE = (
    "Mayo sourdough, pile Gruyère, sharp cheddar, and caramelized onion, "
    "griddle 4 minutes a side; pull it apart before Dad, who said cheese "
    "can't stretch—then make him pay the cheese tax."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
