"""Placard from 3026 — museum wall-card copy for a 2026 household object.

Bounty entry: one sentence of curatorial copy explaining the 2026 rice
cooker's "keep warm" habit to future archaeologists, at most 200 characters.

Prints the entry line and saves it to /output/entry.txt.
"""

import os

ENTRY = (
    "The 2026 rice cooker's 'keep warm' lamp burned day and night, "
    "guarding rice its household had already eaten, "
    "and no one ever thought to switch it off."
)


def main() -> None:
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be exactly one sentence"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "round-trip check: /output/entry.txt must hold the entry line"


if __name__ == "__main__":
    main()
