
"""Programming jokes for the fixit CLI."""

from __future__ import annotations

import random

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the developer go broke? Because he used up all his cache!",
    "There are 10 kinds of people: those who understand binary and those who don't.",
    "Why do Python programmers wear glasses? Because they can't C!",
    "A SQL query walks into a bar and asks: Can I join you?",
    "Why was the JavaScript developer sad? Because he didn't Node how to Express himself.",
    "Why do programmers hate nature? Too many bugs.",
    "Why did the function break up with the variable? It needed more space.",
    "Why did the computer get cold? It left its Windows open.",
    "What is a programmer's favorite place? The Foo Bar.",
    "Why did the programmer quit his job? He didn't get arrays.",
    "Why was the computer tired? It had too many bytes.",
    "Why do programmers love coffee? Because Java keeps them awake.",
    "What do programmers do when they get stuck? They debug their feelings.",
    "Why did the loop never finish? It couldn't find its way out.",
]


def get_random_joke(rng: random.Random | None = None) -> str:
    """Return a random programming joke.

    Args:
        rng: Optional random number generator for reproducible selection.

    Returns:
        A randomly selected programming joke.
    """
    if rng is None:
        rng = random.Random()

    return rng.choice(JOKES)
