"""One Teaspoon Each - a one-line cheeseburger recipe for make.fun.

The recipe is built as a single cookable sequence, not a shopping list.
It starts with the bun so the base is ready before anything hot touches
it, then salts, flattens and sears a thin 45g beef patty to a safe,
specific 160°F. The cheese melts directly on that heat, and the finish
is measured rather than vague: 2 pickle slices for acid and crunch,
then exactly 1 tsp each of diced onion, ketchup and mustard, so the
condiments season the burger instead of drowning it. Every number does
work - portion, temperature, or balance - which is what makes one line
enough to actually cook from.

Validation logic in this file guards the contest format: the entry must
be a single line, carry no leading or trailing whitespace, and stay
within the 160-character limit. A later audit step also checks that the
load-bearing quantities and steps survive any edit.
"""

import os

ENTRY = (
    "Toast 1 soft bun; salt, flatten and sear 45g beef to 160°F, "
    "melt 1 slice American cheese, add 2 pickle slices, "
    "1 tsp each diced onion, ketchup and mustard."
)


def validate_entry(text: str) -> None:
    """Check the contest format rules for a one-line entry."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")


def audit(text: str) -> None:
    """Check that the recipe's load-bearing phrases are all present."""
    required = [
        "1 soft bun",
        "45g beef",
        "160°F",
        "1 slice American cheese",
        "2 pickle slices",
        "1 tsp each diced onion, ketchup and mustard",
    ]
    for phrase in required:
        if phrase not in text:
            raise ValueError(f"missing key phrase: {phrase!r}")


def main() -> None:
    validate_entry(ENTRY)
    audit(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    validate_entry(written)
    audit(written)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
