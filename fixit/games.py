"""Simple game helpers."""

from __future__ import annotations

import random

CHOICES = ("rock", "paper", "scissors")


def play_rock_paper_scissors(
    user_choice: str, rng: random.Random
) -> tuple[str, str]:
    """Play one round and return the computer's choice and the outcome."""
    if user_choice not in CHOICES:
        raise ValueError("choice must be rock, paper, or scissors")

    computer_choice = rng.choice(CHOICES)

    if user_choice == computer_choice:
        result = "Draw"
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        result = "You win"
    else:
        result = "You lose"

    return computer_choice, result
