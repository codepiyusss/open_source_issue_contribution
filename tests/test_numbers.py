"""Tests for the gcd/lcm helper."""

import pytest

from fixit.numbers import gcd_lcm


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
