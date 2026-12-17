"""ROT13 text transformation."""

from __future__ import annotations


def rot13(text: str) -> str:
    """Shift every letter by 13 places, keeping the case as it is.

    Everything else is left alone, so applying it twice gives
    back the original text.
    Raises ValueError if text is not a string.

    Example:
        rot13("Hello") returns "Uryyb".
    """
    if not isinstance(text, str):
        raise ValueError("text must be a string")

    result = ""
    for ch in text:
        # numbers and punctuation are left seperate
        if "a" <= ch <= "z":
            ch = chr((ord(ch) - 97 + 13) % 26 + 97)
        elif "A" <= ch <= "Z":
            ch = chr((ord(ch) - 65 + 13) % 26 + 65)
        result += ch
    return result
