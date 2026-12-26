"""HTML escaping and unescaping helpers."""

import html


def html_escape(text: str, unescape: bool = False) -> str:
    """Escape or unescape special HTML characters.

    Args:
        text: Text to process.
        unescape: If True, decode HTML entities instead of escaping.

    Returns:
        The processed text.

    Raises:
        ValueError: If text is not a non-empty string.
    """
    if not isinstance(text, str) or not text:
        raise ValueError("Error: text must be a non-empty string")

    if not isinstance(unescape, bool):
        raise ValueError("Error: unescape must be a boolean")

    if unescape:
        return html.unescape(text)

    return html.escape(text)