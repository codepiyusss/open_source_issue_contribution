"""HTML escaping helpers, built on the standard ``html`` module."""

import html


def html_escape(text: str) -> str:
    """Escape the special HTML characters in ``text``.

    Example:
        html_escape("<b>Tom & Jerry</b>") returns
        "&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;".

    Raises:
        ValueError: If ``text`` is not a non-empty string.
    """
    if not isinstance(text, str) or not text:
        raise ValueError("Error: text must be a non-empty string")
    return html.escape(text)


def html_unescape(text: str) -> str:
    """Reverse :func:`html_escape`, turning HTML entities back into characters.

    Example:
        html_unescape("&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;") returns
        "<b>Tom & Jerry</b>".

    Raises:
        ValueError: If ``text`` is not a non-empty string.
    """
    if not isinstance(text, str) or not text:
        raise ValueError("Error: text must be a non-empty string")
    return html.unescape(text)
