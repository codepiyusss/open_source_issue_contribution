"""Tests for the Armstrong number checker."""

import pytest

from fixit.numbers import is_armstrong


@pytest.mark.parametrize("n", [0, 1, 153, 370, 9474])
def test_armstrong_numbers_are_detected(n):
    assert is_armstrong(n) is True


@pytest.mark.parametrize("n", [10, 12, 100, 9475])
def test_non_armstrong_numbers_are_rejected(n):
    assert is_armstrong(n) is False


@pytest.mark.parametrize("n", [-1, "153", 1.5, True])
def test_invalid_input_raises_value_error(n):
    with pytest.raises(ValueError):
        is_armstrong(n)
