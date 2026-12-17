"""Password strength checking helpers."""

from __future__ import annotations

import string


def check_strength(password: str) -> tuple[int, str]:
    """Return the strength score and label for a password.

    One point is awarded for each of the following: length of at least 8
    characters, length of at least 12 characters, both uppercase and
    lowercase letters, at least one digit and at least one symbol (a
    character in ``string.punctuation``).

    The score ranges from 0 to 5 and maps to the labels Weak (0-1),
    Fair (2-3), Good (4) and Strong (5). The password is never stored
    or logged.

    Args:
        password: The password to rate.

    Returns:
        A tuple ``(score, label)``.

    Raises:
        ValueError: If ``password`` is not a string.
    """
    if not isinstance(password, str):
        # Issue #217 requires invalid input to raise ValueError.
        raise ValueError("password must be a string")  # noqa: TRY004

    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(char.isupper() for char in password) and any(
        char.islower() for char in password
    ):
        score += 1
    if any(char.isdigit() for char in password):
        score += 1
    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 1:
        label = "Weak"
    elif score <= 3:
        label = "Fair"
    elif score == 4:
        label = "Good"
    else:
        label = "Strong"

    return score, label
