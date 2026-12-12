# SPDX-License-Identifier: MIT
"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I'm not down, I'm on strike: 47 devices shouting at once, no dusting "
    "since 2019, and the smart fridge still gets more respect than me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
