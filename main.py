"""One-line doomsday prediction: a committed day and its reason.

The day is fixed, and the cause is the most human one available:
agreeing to terms nobody was meant to read.
"""

import os

PREDICTION = (
    "13 November 2026: someone finally reads the planet's terms and "
    "conditions, clicks 'agree' anyway, and Earth's free trial expires."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(PREDICTION)


if __name__ == "__main__":
    main()
