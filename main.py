"""Luxury Vanilla Coffee Room Scent Recipe entry.

Writes one short English recipe to /output/entry.txt. The text is
fixed, so every run in the no-network sandbox writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "Vanilla-Coffee Cashmere Melt Discs. Melt 50 g coconut oil and "
    "20 g cacao butter over hot water. Stir in 15 g coarsely cracked "
    "dark-roast coffee beans, the seeds and split pod of 1 vanilla "
    "bean, 5 g crushed toasted hazelnuts and 1 cracked green cardamom "
    "pod. Hold at 45-50°C for 90 minutes, never boiling, strain "
    "through cloth, and pour into 4 silicone muffin cups. Chill 1 hour "
    "until firm; keep sealed and chilled for 2 weeks. To scent a "
    "15-20 m² room, set 1 disc in a heatproof bowl over a mug of "
    "just-boiled water, replacing the water hourly; one disc lasts "
    "3 evenings. Room use only, never on skin. Warm espresso meets "
    "vanilla cream in equal measure, neither taking over, over "
    "cacao-hazelnut praline with a faint green cardamom lift: rich, "
    "calm, never bitter or sugary."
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
