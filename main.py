#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — one sentence, one job, one twist.

The line: a robot tattooist masters the craft (a perfect line, every time)
but misses the meaning (a cover-up is about what the name meant, not the ink).
One job, one knock, no setup, no second joke.
"""
import os

LINE = (
    "In 2027 the robot tattooist will ink a perfect line every time and never "
    "understand why you wanted your ex's name covered, not removed."
)


def main() -> None:
    text = LINE.strip()
    encoded = text.encode("utf-8")
    assert encoded, "line must not be empty"
    assert text == text.strip() and text, "line must not be whitespace only"
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    assert "\n" not in text, "single line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
