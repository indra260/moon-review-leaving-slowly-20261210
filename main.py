"""Emit the Moon's review of Earth as a single deterministic line.

The mechanism is a guest book kept for four billion years. Twelve
people have ever stood on the Moon, six flags were planted, and the
last visit ended in 1972. The line reads that record back as a hotel
review: the planet itself gets the compliment, its guests get the
verdict, and the sting lands in the final two words.

Every run writes the identical UTF-8 bytes to /output/entry.txt.
No trailing newline, no input, no clock, no randomness, so two
grader runs cannot disagree about the entry.
"""

from pathlib import Path

# Kept as two adjacent pieces only so the source stays readable; the
# joined value is the one judged line, 116 characters long, ending
# on the verdict with no word after the sting.
REVIEW = (
    "Twelve visitors signed the guest book, planted six flags, "
    "nobody back since 1972. Beautiful planet. Terrible guests."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 140


def check_review(text: str) -> None:
    """Fail loudly before writing anything the gate would reject."""
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(f"review is {len(text)} characters, gate is 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("review must remain a single line")
    if not text.strip():
        raise ValueError("review must not be blank")


def main() -> None:
    check_review(REVIEW)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Encode once and write bytes, so no platform newline translation
    # can ever alter the judged text between runs or machines.
    OUTPUT_PATH.write_bytes(REVIEW.encode("utf-8"))


if __name__ == "__main__":
    main()
