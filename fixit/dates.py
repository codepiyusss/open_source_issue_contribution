"""Date-related calculations."""

import re
from datetime import date, timedelta
from typing import Optional, Union


def add_days(value: str, days: int) -> str:
    """Return the date after adding the specified number of days."""
    if not isinstance(value, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is None:
        raise ValueError("date must use YYYY-MM-DD format")

    if isinstance(days, bool) or not isinstance(days, int):
        raise ValueError("days must be an integer")

    try:
        start_date = date.fromisoformat(value)
        result = start_date + timedelta(days=days)
    except (ValueError, OverflowError) as exc:
        raise ValueError("invalid date or day offset") from exc

    return result.isoformat()

def age_in_years(birth: str, today: Optional[date] = None) -> int:
    """Return completed years between a birth date and today.

    A 29 February birthday is observed on 1 March in non-leap years.
    """
    if not isinstance(birth, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", birth) is None:
        raise ValueError("birth date must use YYYY-MM-DD format")

    try:
        birth_date = date.fromisoformat(birth)
    except ValueError as exc:
        raise ValueError("birth date must be a valid YYYY-MM-DD date") from exc

    current_date = date.today() if today is None else today
    if not isinstance(current_date, date):
        raise ValueError("today must be a date")

    if birth_date > current_date:
        raise ValueError("birth date cannot be in the future")

    anniversary_day = birth_date.day
    anniversary_month = birth_date.month
    if birth_date.month == 2 and birth_date.day == 29:
        if not _is_leap_year(current_date.year):
            anniversary_month = 3
            anniversary_day = 1

    age = current_date.year - birth_date.year
    if (current_date.month, current_date.day) < (anniversary_month, anniversary_day):
        age -= 1
    return age


def _is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def is_leap_year(year: int) -> bool:
    """Return True if year is a leap year, False otherwise."""
    return _is_leap_year(year)


def days_until(target_date: str, today: Optional[Union[date, str]] = None) -> int:
    """Return the number of days from today until target_date (YYYY-MM-DD)."""
    target = date.fromisoformat(target_date)
    if today is None:
        base = date.today()
    elif isinstance(today, str):
        base = date.fromisoformat(today)
    else:
        base = today
    return (target - base).days

def weekday_name(value):
    d = date.fromisoformat(value)
    return d.strftime("%A")


def week_number(value: str) -> str:
    """Return the ISO week of a date as YYYY-Www."""
    if not isinstance(value, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is None:
        raise ValueError("date must use YYYY-MM-DD format")

    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError("date must be a valid YYYY-MM-DD date") from exc

    iso = parsed.isocalendar()
    return f"{iso.year:04d}-W{iso.week:02d}"
def _next_leap_day(year: int) -> date:
    """Return 29 February of the given year, or the next leap year."""
    while not _is_leap_year(year):
        year += 1
    return date(year, 2, 29)


def next_birthday(birth: str, today: Optional[date] = None) -> int:
    """Return the number of days until the next birthday.

    A 29 February birthday counts down to the next actual 29 February
    (in the next leap year). If today is the birthday, returns 0.
    """
    # Check that birth is a string in strict YYYY-MM-DD format.
    if not isinstance(birth, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", birth) is None:
        raise ValueError("birth date must use YYYY-MM-DD format")

    # Parse the date string and reject invalid calendar dates (e.g. 2000-02-30).
    try:
        birth_date = date.fromisoformat(birth)
    except ValueError as exc:
        raise ValueError("birth date must be a valid YYYY-MM-DD date") from exc

    # Allow callers and tests to pass `today`; otherwise use the current date.
    current_date = date.today() if today is None else today
    if not isinstance(current_date, date):
        raise ValueError("today must be a date")

    # Reject birth dates that are after today.
    if birth_date > current_date:
        raise ValueError("birth date cannot be in the future")

    # For 29 February birthdays, count down to the next actual leap day.
    if birth_date.month == 2 and birth_date.day == 29:
        upcoming = _next_leap_day(current_date.year)
        if upcoming < current_date:
            upcoming = _next_leap_day(current_date.year + 1)
    else:
        # For all other dates, use this year's birthday (or next year's if passed).
        upcoming = date(current_date.year, birth_date.month, birth_date.day)
        if upcoming < current_date:
            upcoming = date(current_date.year + 1, birth_date.month, birth_date.day)

    return (upcoming - current_date).days


def working_days(start: str, end: str) -> int:
    """Return the number of weekdays between two dates, inclusive."""
    if not isinstance(start, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", start) is None:
        raise ValueError("start date must use YYYY-MM-DD format")
    if not isinstance(end, str) or re.fullmatch(r"\d{4}-\d{2}-\d{2}", end) is None:
        raise ValueError("end date must use YYYY-MM-DD format")

    try:
        start_date = date.fromisoformat(start)
        end_date = date.fromisoformat(end)
    except ValueError as exc:
        raise ValueError("invalid date") from exc

    if start_date > end_date:
        raise ValueError("start date cannot be after end date")

    count = 0
    current = start_date
    while current <= end_date:
        if current.weekday() < 5:
            count += 1
        current += timedelta(days=1)

    return count
