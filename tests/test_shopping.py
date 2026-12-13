"""Tests for the bill splitter."""

import pytest

from fixit.shopping import split_bill


def test_split_bill_normal_input():
    result = split_bill(1200, percent=10, people=4)
    assert result == {"tip": 120.0, "total": 1320.0, "per_person": 330.0}


def test_split_bill_defaults():
    result = split_bill(100)
    assert result == {"tip": 10.0, "total": 110.0, "per_person": 110.0}


def test_split_bill_rounds_to_two_decimals():
    result = split_bill(10, percent=0, people=3)
    assert result["per_person"] == 3.33


@pytest.mark.parametrize(
    "kwargs",
    [{"amount": -1}, {"amount": 10, "percent": -5}, {"amount": 10, "people": 0}],
)
def test_split_bill_invalid_input(kwargs):
    with pytest.raises(ValueError):
        split_bill(**kwargs)
