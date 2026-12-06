"""Write the competition entry to /output/entry.txt.

The entry is one spoken line: the excuse a developer blurts out in the
first second after deleting the production database.

The gate requires UTF-8 text of 1 to 140 characters, not only white
space, so the program checks that before writing and writes the line
exactly, with no trailing newline.
"""

import os

ENTRY = "It ran in 0.04 seconds! That's how I knew it worked \u2014 and how I knew the whole database was gone forever."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not (1 <= len(ENTRY) <= 140):
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-140")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
