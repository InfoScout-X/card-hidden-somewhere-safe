"""The Funniest One-Line Excuse for Forgetting a Birthday.

Gate: /output/entry.txt, UTF-8, 1-200 characters, exactly one line.
"""

import os

ENTRY = (
    "I didn't forget your birthday — I remembered it so hard last Tuesday "
    "that I bought a card, hid it somewhere safe, and now neither of us will ever see it again."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
