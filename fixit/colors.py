"""Convert colors between hex notation and RGB triples."""

import re
from typing import Tuple

_HEX_PATTERN = re.compile(r"#?([0-9a-fA-F]{6})")


def hex_to_rgb(value: str) -> Tuple[int, int, int]:
    """Parse a six-digit hex color such as ``#ff8800`` into an RGB tuple.

    >>> hex_to_rgb("#ff8800")
    (255, 136, 0)
    """
    match = _HEX_PATTERN.fullmatch(value.strip())
    if match is None:
        raise ValueError(f"invalid hex color: {value!r}")
    digits = match.group(1)
    return (int(digits[0:2], 16), int(digits[2:4], 16), int(digits[4:6], 16))


def contrast_ratio(first: str, second: str) -> float:
    """Return the WCAG contrast ratio between two six-digit hex colors."""
    def luminance(value: str) -> float:
        channels = (component / 255 for component in hex_to_rgb(value))
        linear = (
            c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
            for c in channels
        )
        return sum(weight * c for weight, c in zip((0.2126, 0.7152, 0.0722), linear))

    lighter, darker = sorted((luminance(first), luminance(second)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def rgb_to_hex(red: int, green: int, blue: int) -> str:
    """Return the lowercase hex notation for an RGB triple.

    >>> rgb_to_hex(255, 136, 0)
    '#ff8800'
    """
    for component in (red, green, blue):
        if isinstance(component, bool) or not isinstance(component, int):
            raise ValueError("RGB values must be integers")
        if not 0 <= component <= 255:
            raise ValueError("RGB values must be between 0 and 255")
    return f"#{red:02x}{green:02x}{blue:02x}"


def parse_rgb(value: str) -> Tuple[int, int, int]:
    """Parse a comma-separated triple such as ``255,136,0``.

    >>> parse_rgb("255,136,0")
    (255, 136, 0)
    """
    parts = value.split(",")
    if len(parts) != 3:
        raise ValueError(f"invalid RGB color: {value!r}")
    try:
        red, green, blue = (int(part.strip()) for part in parts)
    except ValueError:
        raise ValueError(f"invalid RGB color: {value!r}") from None
    rgb_to_hex(red, green, blue)  # validates the range
    return red, green, blue


def convert_color(value: str) -> str:
    """Convert hex to RGB, or RGB to hex, depending on the input form.

    A hex input such as ``#ff8800`` returns ``rgb(255, 136, 0)``; an RGB
    input such as ``255,136,0`` returns ``#ff8800``.

    Raises ValueError for malformed input or components above 255.
    """
    text = value.strip()
    if text.startswith("#"):
        red, green, blue = hex_to_rgb(text)
        return f"rgb({red}, {green}, {blue})"
    red, green, blue = parse_rgb(text)
    return rgb_to_hex(red, green, blue)
