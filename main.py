"""Write one sentence: the umbrella's excuse for flipping in the storm."""

import os

# The umbrella's grievance is almost reasonable — a hundred drizzles of
# unthanked service — so the shameless part lands at the end, where it
# lets the owner carry the rain for once.
OPENING = "Look, I carried you through a hundred drizzles without a thank-you, "
CLOSING = (
    "so when that gust flipped me inside out outside your meeting, "
    "I let you carry the rain for once."
)


def main() -> None:
    line = OPENING + CLOSING
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert line.count(".") == 1 and line.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
