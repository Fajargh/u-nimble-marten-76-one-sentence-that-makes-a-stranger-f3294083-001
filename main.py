#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, observant sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "You look like someone who still holds the door for the person "
    "behind you, and I hope the rest of your day holds a few doors "
    "open for you too."
)


def main():
    # Gate checks, mirroring the competition rules: one sentence,
    # 1-280 characters, no links, no wallet addresses.
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 chars"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "must be exactly one sentence"
    )
    assert "http" not in SENTENCE and "://" not in SENTENCE, "no links"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
