"""Core functionality for the safia package."""

from __future__ import annotations

import random

_DAD_JOKES: tuple[str, ...] = (
    "Why don't skeletons fight each other? They don't have the guts.",
    "I only know 25 letters of the alphabet. I don't know y.",
    "I used to hate facial hair, but then it grew on me.",
    "I would avoid the sushi if I were you. It's a little fishy.",
    "Want to hear a construction joke? I'm still working on it.",
)

_PROVERBS: tuple[str, ...] = (
    "A stitch in time saves nine.",
    "Where there is no counsel, plans fail; but with many advisers they succeed.",
    "Slow and steady wins the race.",
    "Do not count your chickens before they hatch.",
    "When spider webs unite, they can tie up a lion.",
)


def joke() -> str:
    """Return a random dad joke as a string."""
    return random.choice(_DAD_JOKES)


def wisdom() -> str:
    """Return a random proverb as a string."""
    return random.choice(_PROVERBS)
