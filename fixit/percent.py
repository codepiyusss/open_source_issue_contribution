"""Percentage helper: work out what percent one number is of another."""

import math


def percent_of(part: float, whole: float) -> float:
    """Return ``part`` percent of ``whole``, rounded to 2 decimals.

    Args:
        part: The percentage to take, for example 15 for 15%.
        whole: The number to take the percentage of.

    Returns:
        ``part`` percent of ``whole``, rounded to two decimal places.

    Raises:
        ValueError: If either argument is not a finite number.
    """
    for name, value in (("percent", part), ("whole", whole)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")

    return round(part / 100 * whole, 2)