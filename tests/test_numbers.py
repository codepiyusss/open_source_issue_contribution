"""Tests for the gcd/lcm helper."""

import pytest

from fixit.numbers import gcd_lcm

from fixit.numbers import digit_sum


def test_digit_sum_normal():
    assert digit_sum(1234) == 10


def test_digit_sum_zero():
    assert digit_sum(0) == 0


def test_digit_sum_single_digit():
    assert digit_sum(7) == 7


def test_digit_sum_root():
    assert digit_sum(9875, root=True) == 2


def test_digit_sum_root_single_digit():
    assert digit_sum(5, root=True) == 5


def test_digit_sum_negative():
    with pytest.raises(ValueError):
        digit_sum(-123)


def test_digit_sum_invalid_type():
    with pytest.raises(ValueError):
        digit_sum("123")


def test_digit_sum_bool():
    with pytest.raises(ValueError):
        digit_sum(True)


def test_gcd_and_lcm_of_normal_numbers():
    assert gcd_lcm(12, 18) == (6, 36)
    assert gcd_lcm(7, 13) == (1, 91)


def test_gcd_and_lcm_when_one_divides_the_other():
    assert gcd_lcm(4, 8) == (4, 8)
    assert gcd_lcm(1, 9) == (1, 9)


def test_gcd_and_lcm_of_equal_numbers():
    assert gcd_lcm(5, 5) == (5, 5)


@pytest.mark.parametrize("a, b", [(0, 5), (5, 0), (-3, 6), (6, -3), (2.5, 4)])
def test_invalid_input_raises_value_error(a, b):
    with pytest.raises(ValueError):
        gcd_lcm(a, b)
