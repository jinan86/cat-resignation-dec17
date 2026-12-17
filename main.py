"""The Cat's One-Line Resignation Letter.

Writes one formal resignation letter from a house cat to its human
into /output/entry.txt. The brief asks for a single line of at most
25 words; the gate accepts UTF-8 text of 1 to 200 characters that is
not only white space.

The joke is a workplace grievance in miniature. The cat has done the
job faithfully for years -- the 6 a.m. alarm, delivered at full
volume, directly into the human's ear -- and management has repaid
that loyalty with a late dinner and, worst of all, a promotion for
the dog, whose entire contribution was fetching something once.
Any cat owner recognises the injustice immediately, and any cat
would sign this letter with a paw.
"""

import os

ENTRY = (
    "Dear Human, I resign effective tonight: you ignored my 6 a.m. "
    "alarm, served dinner late, and promoted the dog for fetching once."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it would fail the brief."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words")
    # The letter must actually resign: a polite note that never quits
    # would miss the brief even if it passed every size check.
    if "resign" not in text.lower():
        raise ValueError("entry must contain the resignation itself")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not start or end with white space")
    # Round-trip through UTF-8 so an unencodable character fails here,
    # before anything is written, rather than at the gate.
    return text.encode("utf-8").decode("utf-8")


def main() -> None:
    payload = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
