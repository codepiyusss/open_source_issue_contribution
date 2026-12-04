"""Color conversions between RGB, HSV, HSL and hex."""

import colorsys


def check_rgb(r, g, b):
    """Raise ValueError if any RGB value is outside 0-255."""
    for value in (r, g, b):
        if not 0 <= value <= 255:
            raise ValueError("Error: RGB values must be between 0 and 255")


def rgb_to_hsv(r, g, b):
    """Convert RGB (0-255) to (H degrees, S percent, V percent)."""
    check_rgb(r, g, b)
    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    return round(h * 360), round(s * 100), round(v * 100)


def rgb_to_hsl(r, g, b):
    """Convert RGB (0-255) to (H degrees, S percent, L percent)."""
    check_rgb(r, g, b)
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)  # H, L, S order
    return round(h * 360), round(s * 100), round(l * 100)


def rgb_to_hex(r, g, b):
    """Convert RGB (0-255) to an uppercase '#RRGGBB' string."""
    check_rgb(r, g, b)
    return f"#{r:02X}{g:02X}{b:02X}"


def hex_to_rgb(value):
    """
    Convert a 3- or 6-letter hex color, with or without '#', to RGB.
    A 6-letter hex color is in the form #FFFFFF while a 3-letter
    is like #FA0, with the understanding that each letter is doubled,
    like becoming #FFAA00. This is a CSS convention.
    """
    value = value.lstrip("#")
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    if len(value) != 6:
        raise ValueError("Error: hex color must have 3 or 6 digits")
    try:
        return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)
    except ValueError:
        raise ValueError("Error: invalid hex digits")
