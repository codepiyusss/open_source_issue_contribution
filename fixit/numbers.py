"""Numeric helpers for the fixit CLI."""


def factorial(n: int) -> int:
    """Return n! computed with a loop.

    Raises ValueError for negative numbers and values above 1000.
    """
    if n < 0:
        raise ValueError("factorial is only defined for non-negative integers")
    if n > 1000:
        raise ValueError("number is too large (max 1000)")

    result = 1
    for factor in range(2, n + 1):
        result *= factor
    return result
