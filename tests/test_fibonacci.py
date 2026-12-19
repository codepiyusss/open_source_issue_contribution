"""Tests for the Fibonacci number generator."""

import pytest

from fixit.numbers import fibonacci


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, [0]),
        (2, [0, 1]),
        (8, [0, 1, 1, 2, 3, 5, 8, 13]),
        (10, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]),
    ],
)
def test_fibonacci_normal_input(n, expected):
    assert fibonacci(n) == expected


def test_fibonacci_edge_case():
    assert fibonacci(1) == [0]


@pytest.mark.parametrize("n", [0, -1, 1001])
def test_fibonacci_invalid_input(n):
    with pytest.raises(ValueError):
        fibonacci(n)
