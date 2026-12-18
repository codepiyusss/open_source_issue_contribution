"""Mean, median and mode helpers."""

import math
from collections import Counter


def describe(numbers: list) -> dict:
    """Return the mean, median and mode of a sequence of numbers.

    When several values are equally frequent, the mode is the smallest of
    them.

    Args:
        numbers: One or more finite numbers.

    Returns:
        A dictionary with ``mean``, ``median`` and ``mode``, all floats.

    Raises:
        ValueError: If the sequence is empty or contains a value that is
            not a finite number.
    """
    values = list(numbers)
    if not values:
        raise ValueError("Error: at least one number is required")

    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: all values must be numbers, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: all values must be finite, got {value!r}")

    ordered = sorted(values)
    count = len(ordered)
    mean = sum(ordered) / count

    middle = count // 2
    if count % 2:
        median = float(ordered[middle])
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2

    frequencies = Counter(ordered)
    highest = max(frequencies.values())
    mode = min(value for value, times in frequencies.items() if times == highest)

    return {"mean": float(mean), "median": float(median), "mode": float(mode)}
