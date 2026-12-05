#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Offline entrypoint: writes a single-sentence restaurant review of the Moon
to /output/entry.txt. No network, no secrets, no input files.
"""

import os

SENTENCE = (
    "After a fourteen-day wait for a table, the crater-view dining room "
    "served a superb tasting menu, though the soup kept floating off the "
    "spoon and the bill, like everything else here, refused to come back "
    "down to Earth."
)


def main() -> None:
    # Gate check, mirroring the server gate: 1-240 UTF-8 chars, one sentence.
    assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "must be one sentence"
    assert SENTENCE.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
