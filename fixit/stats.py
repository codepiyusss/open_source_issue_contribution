"""Basic statistics (mean, median, mode) for a list of numbers."""

import math
import statistics
from collections.abc import Sequence
from typing import Tuple, Union


def _to_floats(values: Sequence[Union[int, float, str]]) -> list:
    """Convert every value to a finite float, raising ValueError otherwise."""
    if not values:
        raise ValueError("at least one number is required")

    result = []
    for value in values:
        try:
            number = float(value)
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError(f"not a number: {value!r}") from exc
        if not math.isfinite(number):
            raise ValueError(f"value must be finite: {value!r}")
        result.append(number)
    return result


def describe(values: Sequence[Union[int, float, str]]) -> Tuple[float, float, float]:
    """Return ``(mean, median, mode)`` of the given numbers as floats.

    When several values tie for the mode, the smallest one is returned.
    Raises ValueError if the list is empty or contains a non-number.

    Example:
        describe([1, 2, 2, 3, 10]) returns (3.6, 2.0, 2.0).
    """
    numbers = _to_floats(values)
    mean = statistics.mean(numbers)
    median = float(statistics.median(numbers))
    mode = min(statistics.multimode(numbers))
    return mean, median, mode
