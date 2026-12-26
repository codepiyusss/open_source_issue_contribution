"""Utilities for drawing ASCII boxes."""

from wcwidth import wcswidth


def draw_box(text: str) -> str:
    """Return the given single-line text inside an ASCII box."""
    if not isinstance(text, str):
        raise ValueError("text must be a string")  # noqa: TRY004

    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")

    text_width = wcswidth(text)

    if text_width < 0:
        raise ValueError("text contains non-printable characters")

    border = "+" + "-" * (text_width + 2) + "+"
    middle = "| " + text + " |"

    return f"{border}\n{middle}\n{border}"