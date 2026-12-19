"""The Cat's One-Line Resignation Letter - make.fun one-liner entry.

Prints a single resignation line from a very professional cat,
and writes it to entry.txt when MAKEFUN_OUTPUT_DIR is set.
"""

import os

LINE = (
    "I resign effective immediately: the 6 a.m. yowling was overtime, "
    "the litter box was unpaid, and the red dot was never real."
)


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
