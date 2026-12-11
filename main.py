#!/usr/bin/env python3
"""Write the dying laptop's last words to /output/entry.txt."""

import os

LINE = "You had 99% to find my charger. Ninety-nine. Percent."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
