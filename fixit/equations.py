"""Equation solvers for the fixit CLI."""

import cmath
from typing import Tuple, Union

Number = Union[float, complex]


def _clean(value: complex) -> Number:
    """Return a float when the imaginary part is zero, else the complex."""
    if value.imag == 0:
        return float(value.real)
    return value


def solve_quadratic(a: float, b: float, c: float) -> Tuple[Number, Number]:
    """Return the two roots (x1, x2) of a*x^2 + b*x + c = 0.

    x1 uses +sqrt(discriminant). Negative discriminants give complex
    roots. Raises ValueError when a is 0.
    """
    if a == 0:
        raise ValueError("a must not be 0")
    discriminant = b * b - 4 * a * c
    root = cmath.sqrt(discriminant)
    x1 = (-b + root) / (2 * a)
    x2 = (-b - root) / (2 * a)
    return _clean(x1), _clean(x2)
