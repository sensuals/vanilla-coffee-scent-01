"""Luxury Vanilla Coffee Room Scent Recipe entry.

Writes one short English recipe to /output/entry.txt. The text is
fixed, so every run in the no-network sandbox writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "Toasted Vanilla-Coffee Simmer. Dry-toast 18 g coarsely cracked "
    "dark-roast coffee beans, 5 g cacao nibs and 2 cracked green "
    "cardamom pods in a pan for 90 seconds, until glossy and fragrant. "
    "Add 750 ml water, 12 g dark brown sugar, 3 g orange zest strips "
    "and a pinch of fine salt. Simmer at 70-80 C, never boiling, lid "
    "ajar, for 20 minutes. Off the heat, stir in 2 tsp vanilla extract "
    "and rest covered 5 minutes. Room scent only; top up with hot "
    "water to reuse once. It smells like vanilla cream poured over "
    "fresh espresso, rounded by cacao and brown sugar, with a clean "
    "citrus edge."
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 800


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    check_entry(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
