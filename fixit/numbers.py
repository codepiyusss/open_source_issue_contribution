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


def digit_sum(n: int, root: bool = False) -> int:
    """Return the sum of the digits of a non-negative integer.

    If root is True, repeat the digit sum until one digit remains.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("number must be a non-negative integer")

    def sum_digits(value: int) -> int:
        total = 0

        while value > 0:
            total += value % 10
            value //= 10

        return total

    result = sum_digits(n)

    if root:
        while result >= 10:
            result = sum_digits(result)

    return result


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


def pascal_triangle(n: int) -> list[list[int]]:
    """Return the first n rows of Pascal's triangle."""
    if not 1 <= n <= 30:
        raise ValueError("n must be between 1 and 30")

    rows = []

    for i in range(n):
        row = [1] * (i + 1)

        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]

        rows.append(row)

    return rows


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


def is_armstrong(n: int) -> bool:
    """Return True if ``n`` is an Armstrong number.

    An Armstrong number equals the sum of its digits, each raised to the
    power of the number of digits (for example 153 = 1**3 + 5**3 + 3**3).

    Args:
        n: A non-negative integer.

    Returns:
        ``True`` if ``n`` is an Armstrong number, otherwise ``False``.

    Raises:
        ValueError: If ``n`` is not a non-negative integer.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError(
            f"Error: number must be a non-negative integer, got {n!r}"
        )
    digits = str(n)
    power = len(digits)
    return sum(int(digit) ** power for digit in digits) == n


def fibonacci(n):
    """
    Behavior: N must be between 1 and 1000. The sequence starts 0 1 1 2 3 5. Print the numbers separated by spaces.
    """
    if n < 1 or n > 1000:
        raise ValueError("N must be between 1 and 1000")

    result = []
    a, b = 0, 1

    for _ in range(n):
        result.append(a)
        a, b = b, a + b

    return result


def factorial(n: int) -> int:
    """
    Return the factorial of a non-negative integer.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0 or n > 1000:
        raise ValueError("number must be between 0 and 1000")

    result = 1
    for value in range(2, n + 1):
        result *= value
    return result


def divisors(n: int) -> List[int]:
    """Return all divisors of n in ascending order."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("n must be a positive integer")

    
    result = []
    for i in range(1, n + 1):
        if n % i == 0:
            result.append(i)
    return result


def prime_factors(n: int) -> List[int]:
    """Return the prime factors of n in ascending order, with repeats."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 2:
        raise ValueError("n must be an integer of at least 2")

    factors = []
    remaining = n
    divisor = 2
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor
        divisor += 1 if divisor == 2 else 2
    if remaining > 1:
        factors.append(remaining)
    return factors
