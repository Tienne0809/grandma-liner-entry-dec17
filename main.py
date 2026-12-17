"""Grandma's Funniest One-Liner — one line, written to /output/entry.txt."""

import os

LINE = (
    "Your cousin called twice this week; it's on the fridge tally. "
    "Soup's on for twelve. Sunday, sweetheart. Love, Grandma"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
