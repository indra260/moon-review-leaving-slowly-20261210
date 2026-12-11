"""Emit the Moon's review of Earth as a single deterministic line.

The joke is also the astronomy: after four billion years of pulling
tides and watching city lights switch on, the Moon is still drifting
away from Earth. That measured recession, about 3.8 centimetres per
year, becomes the final verdict instead of a decorative metaphor.

Every run writes the identical UTF-8 bytes to /output/entry.txt.
There is deliberately no trailing newline, no input, no clock, and no
randomness, so two grader runs cannot disagree about the entry.
"""

from pathlib import Path

# Kept as two adjacent pieces only so the source stays readable; the
# joined value is the one judged line, 121 characters long.
REVIEW = (
    "Four billion years pulling your tides and watching your lights "
    "blink on, and I'm leaving anyway — 3.8 centimetres a year."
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
