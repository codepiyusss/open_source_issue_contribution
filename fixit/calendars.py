"""Calendar helpers."""

import calendar


def month_calendar(year: int, month: int) -> str:
    """Return a text calendar for one month.

    Example:
        month_calendar(2026, 12) returns a calendar headed
        "December 2026", with weeks starting on Monday.

    Raises:
        ValueError: if month is not between 1 and 12, or year is
        not between 1 and 9999.
    """
    if not 1 <= month <= 12:
        raise ValueError("month must be between 1 and 12")
    if not 1 <= year <= 9999:
        raise ValueError("year must be between 1 and 9999")
    return calendar.month(year, month)
