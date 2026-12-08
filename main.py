#!/usr/bin/env python3
"""One line of plain advice for someone starting over.

Writes exactly one sentence (1-120 characters) to /output/entry.txt.
"""

import os
import re

SENTENCE = (
    "This morning I emptied one drawer, bagged the mess by the door, "
    "and left the shelf bare so today has a place to start."
)


def main() -> None:
    sentence = SENTENCE.strip()
    # Exactly one sentence: a single terminal period, no other sentence ends.
    assert sentence, "sentence must not be empty"
    assert 1 <= len(sentence) <= 120, (
        f"sentence must be 1-120 characters, got {len(sentence)}"
    )
    assert sentence.count(".") == 1 and sentence.endswith("."), (
        "sentence must contain exactly one sentence"
    )
    assert not re.search(r"[.!?]\s", sentence), (
        "sentence must not contain a second sentence"
    )

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")

    # Round-trip check: what landed on disk must be exactly the sentence.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == sentence + "\n", "entry.txt content mismatch"
    assert written.count("\n") == 1, "entry.txt must be a single line"

    print(sentence)
    print(f"characters: {len(sentence)}")


if __name__ == "__main__":
    main()
