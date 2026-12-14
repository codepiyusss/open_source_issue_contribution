"""Greatest common divisor and least common multiple helpers."""

import math
from typing import List, Tuple


def _check_positive(*values: int) -> None:
    """Raise ValueError unless every value is a positive integer."""
    for value in values:
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError(
                f"Error: both numbers must be positive integers, got {value!r}"
            )


def gcd_lcm(a: int, b: int) -> Tuple[int, int]:
    """Return the greatest common divisor and least common multiple of two numbers.

    Args:
        a: First positive integer.
        b: Second positive integer.

    Returns:
        A tuple ``(gcd, lcm)``.

    Raises:
        ValueError: If either number is not a positive integer.
    """
    _check_positive(a, b)
    divisor = math.gcd(a, b)
    return divisor, a // divisor * b


def collatz_sequence(n: int) -> List[int]:
    """Return the Collatz sequence starting at ``n`` and ending at 1.

    Even numbers are divided by 2 and odd numbers are multiplied by 3 and
    increased by 1, until the value reaches 1.

    Args:
        n: Starting positive integer.

    Returns:
        A list of integers beginning with ``n`` and ending with ``1``.

    Raises:
        ValueError: If ``n`` is not a positive integer.
    """
    _check_positive(n)
    sequence = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        sequence.append(n)
    return sequence
