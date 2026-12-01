"""One Word Monday — entry program.

Writes the single-word entry to /output/entry.txt and prints it.
"""

import os

ENTRY = "Nope."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
