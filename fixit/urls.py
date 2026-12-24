"""Percent-encoding helpers for URLs."""

import re
from urllib.parse import quote, unquote

_BAD_PERCENT = re.compile(r"%(?![0-9A-Fa-f]{2})")


def url_encode(text: str) -> str:
    """Percent-encode every special character in ``text`` for use in a URL.

    Example:
        url_encode("hello world&x") returns "hello%20world%26x".

    Raises:
        ValueError: If ``text`` is not a non-empty string.
    """
    if not isinstance(text, str) or not text:
        raise ValueError("Error: text must be a non-empty string")
    return quote(text, safe="")


def url_decode(text: str) -> str:
    """Reverse :func:`url_encode`.

    A ``+`` stays a plus sign: this is percent-encoding, not HTML
    form encoding.

    Example:
        url_decode("hello%20world%26x") returns "hello world&x".

    Raises:
        ValueError: If ``text`` is not a non-empty string, or contains
            a ``%`` that is not followed by two hex digits.
    """
    if not isinstance(text, str) or not text:
        raise ValueError("Error: text must be a non-empty string")
    if _BAD_PERCENT.search(text):
        raise ValueError("Error: text contains invalid percent-encoding")
    return unquote(text)
