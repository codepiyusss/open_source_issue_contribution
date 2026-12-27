import colorsys
import re
from typing import Tuple

# Optional number-to-string mapping for common basic values (0–255)
BASIC_NUMBER_WORDS = {
    0: "zero",
    255: "max",
}


def rgb_to_hsv(rgb: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Convert (R, G, B) [0-255] to (H [0-360], S [0-100], V [0-100])."""
    r, g, b = (c / 255.0 for c in rgb)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return round(h * 360), round(s * 100), round(v * 100)


def rgb_to_hsl(rgb: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Convert (R, G, B) [0-255] to (H [0-360], S [0-100], L [0-100])."""
    r, g, b = (c / 255.0 for c in rgb)
    h, l, s = colorsys.rgb_to_hls(r, g, b)  # Note: colorsys uses HLS order
    return round(h * 360), round(s * 100), round(l * 100)


def rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    """Convert (R, G, B) [0-255] to #RRGGBB hex string."""
    r, g, b = rgb
    return f"#{r:02X}{g:02X}{b:02X}"


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    """Convert #RRGGBB (or RRGGBB) hex string to (R, G, B) tuple."""
    cleaned = hex_color.strip().lstrip("#")
    if len(cleaned) == 3:
        cleaned = "".join(ch * 2 for ch in cleaned)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", cleaned):
        raise ValueError(f"Invalid hex color: {hex_color}")
    return int(cleaned[0:2], 16), int(cleaned[2:4], 16), int(cleaned[4:6], 16)


def parse_rgb(raw: str) -> Tuple[int, int, int]:
    """Parse '(255, 255, 255)' or '255,255,255' into a validated (R, G, B) tuple."""
    nums = re.findall(r"-?\d+", raw)
    if len(nums) != 3:
        raise ValueError(f"Expected 3 RGB values, got: {raw}")
    r, g, b = (int(n) for n in nums)
    if not all(0 <= c <= 255 for c in (r, g, b)):
        raise ValueError("RGB values must be between 0 and 255.")
    return r, g, b


def convert_color(mode: str, value: str) -> str:
    """CLI dispatcher matching: fixit color <mode> <value>."""
    mode = mode.lower()
    if mode == "rgbhsv":
        return str(rgb_to_hsv(parse_rgb(value)))
    if mode == "rgbhsl":
        return str(rgb_to_hsl(parse_rgb(value)))
    if mode == "rgbhex":
        return rgb_to_hex(parse_rgb(value))
    if mode == "hexrgb":
        return str(hex_to_rgb(value))
    raise ValueError(
        f"Unsupported mode '{mode}'. Use: rgbhsv, rgbhsl, rgbhex, or hexrgb."
    )
