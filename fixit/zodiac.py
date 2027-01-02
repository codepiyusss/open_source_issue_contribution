"""Western zodiac sign calculations."""

import re
from datetime import date

ZODIAC_SIGNS = (
    ((3, 21), (4, 19), "Aries"),
    ((4, 20), (5, 20), "Taurus"),
    ((5, 21), (6, 20), "Gemini"),
    ((6, 21), (7, 22), "Cancer"),
    ((7, 23), (8, 22), "Leo"),
    ((8, 23), (9, 22), "Virgo"),
    ((9, 23), (10, 22), "Libra"),
    ((10, 23), (11, 21), "Scorpio"),
    ((11, 22), (12, 21), "Sagittarius"),
    ((12, 22), (1, 19), "Capricorn"),
    ((1, 20), (2, 18), "Aquarius"),
    ((2, 19), (3, 20), "Pisces"),
)


def zodiac_sign(value: str) -> str:
    """Return the Western zodiac sign for a date in YYYY-MM-DD format."""
    if not isinstance(value, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is None:
        raise ValueError("date must use YYYY-MM-DD format")

    try:
        birth_date = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError("invalid date") from exc

    month_day = (birth_date.month, birth_date.day)

    for start, end, sign in ZODIAC_SIGNS:
        if start <= end:
            if start <= month_day <= end:
                return sign
        elif month_day >= start or month_day <= end:
            return sign

    raise ValueError("invalid date")