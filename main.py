"""One Teaspoon Each - entry for the One-Line Cheeseburger Recipe contest."""

from pathlib import Path

ENTRY = (
    "Toast 1 soft bun; salt, flatten and sear 45g beef to 160°F, "
    "melt 1 slice American cheese, add 2 pickle slices, "
    "1 tsp each diced onion, ketchup and mustard."
)


def validate_entry(entry):
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


REQUIRED = [
    "1 soft bun",
    "45g beef",
    "160°F",
    "1 slice American cheese",
    "2 pickle slices",
    "1 tsp each diced onion, ketchup and mustard",
]


def audit_entry(entry):
    missing = [item for item in REQUIRED if item not in entry]
    if missing:
        raise ValueError(f"entry is missing required items: {missing}")
    return entry


def main():
    entry = audit_entry(validate_entry(ENTRY))
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != entry:
        raise ValueError("read-back does not match entry")
    print(written)
    print(len(written))


if __name__ == "__main__":
    main()
