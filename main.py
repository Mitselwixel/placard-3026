"""Placard from 3026 — museum wall-card copy for a 2026 household object.

Prints the entry line and saves it to entry.txt.
"""

ENTRY = (
    "The 2026 rice cooker's 'keep warm' lamp burned day and night, "
    "guarding rice its household had already eaten, "
    "and no one ever thought to switch it off."
)


def main() -> None:
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
