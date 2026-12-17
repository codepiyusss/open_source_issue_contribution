"""Colorize True and False results for terminal output."""

from __future__ import annotations

import os
import sys
from typing import Optional, TextIO

GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"


def supports_color(stream: Optional[TextIO] = None) -> bool:
    """Return True when stream is a terminal and NO_COLOR is not set.

    NO_COLOR counts as set whenever the variable is present in the
    environment, even with an empty value, as suggested by
    https://no-color.org. A stream without an isatty() method is
    treated as not being a terminal.

    Example:
        supports_color() is True only for an interactive stdout.
    """
    if stream is None:
        stream = sys.stdout

    if os.environ.get("NO_COLOR") is not None:
        return False

    isatty = getattr(stream, "isatty", None)
    return bool(isatty and isatty())


def colorize_bool(value: bool, stream: Optional[TextIO] = None) -> str:
    """Return "True" in green or "False" in red when color is supported.

    Plain "True"/"False" is returned for a non-terminal stream or when
    the NO_COLOR environment variable is set, so pipes and tests never
    see ANSI escape codes.

    Example:
        print(colorize_bool(True)) prints True in green in a terminal.
    """
    text = "True" if value else "False"

    if not supports_color(stream):
        return text

    color = GREEN if value else RED
    return f"{color}{text}{RESET}"
