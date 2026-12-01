#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes a one-line hotel review, in a cat's voice, to /output/entry.txt
(the gate reads that file: UTF-8 text, 1 to 159 characters) and prints it.
"""

import os

ENTRY = "Food: kibble, late. Bed: a sunbeam on the floor. Staff: one human, speaks baby talk, tips in scratches. Checkout: never — five stars, would shed here again."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
