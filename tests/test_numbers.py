import pytest

from fixit import numbers


def test_factorial_zero():
    assert numbers.factorial(0) == 1


def test_factorial_five():
    assert numbers.factorial(5) == 120


def test_factorial_ten():
    assert numbers.factorial(10) == 3628800


def test_factorial_negative_raises():
    with pytest.raises(ValueError):
        numbers.factorial(-1)


def test_factorial_above_1000_raises():
    with pytest.raises(ValueError):
        numbers.factorial(1001)
