"""Writes one line: an excuse for forgetting a birthday."""

import os

LINE = (
    "I rehearsed your birthday speech in the shower so many times that "
    "my brain filed it under 'already delivered' — the shampoo bottle "
    "loved it, by the way."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
