
"""Simple game helpers."""

from __future__ import annotations

import random

CHOICES = ("rock", "paper", "scissors")

ANSWERS = [
    "It is certain.",
    "Without a doubt.",
    "Yes, definitely.",
    "You may rely on it.",
    "Most likely.",
    "Outlook good.",
    "Yes.",
    "Ask again later.",
    "Cannot predict now.",
    "Don't count on it.",
    "My reply is no.",
]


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


def magic_8_ball(question: str, rng: random.Random | None = None) -> str:
    """Return a random answer to a yes/no question."""
    if question.strip() == "":
        raise ValueError("Question cannot be empty.")

    if rng is None:
        rng = random.Random()

    index = rng.randint(0, len(ANSWERS) - 1)
    return ANSWERS[index]


def check_tictactoe(board: str) -> str:
    """Return the current state of a 3x3 Tic-Tac-Toe board."""
    if len(board) != 9:
        raise ValueError("Board must contain exactly 9 characters.")

    if any(cell not in "XO-" for cell in board):
        raise ValueError("Board can contain only X, O, and -.")

    winning_lines = (
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    )

    x_wins = any(
        all(board[index] == "X" for index in line)
        for line in winning_lines
    )

    o_wins = any(
        all(board[index] == "O" for index in line)
        for line in winning_lines
    )

    if x_wins and o_wins:
        raise ValueError("Both players cannot win.")

    if x_wins:
        return "X wins"

    if o_wins:
        return "O wins"

    if "-" not in board:
        return "Draw"

    return "In progress"
