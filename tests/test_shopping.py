"""Tests for the bill splitter and GST calculator."""

import pytest

from fixit.cli import main
from fixit.shopping import calculate_gst, split_bill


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


def test_calculate_gst_normal_input():
    assert calculate_gst(1000, rate=18) == {"gst": 180.0, "total": 1180.0}


def test_calculate_gst_default_rate():
    assert calculate_gst(1000) == {"gst": 180.0, "total": 1180.0}


def test_calculate_gst_inclusive():
    assert calculate_gst(1180, rate=18, inclusive=True) == {
        "gst": 180.0,
        "total": 1180.0,
    }


def test_calculate_gst_rounds_to_two_decimals():
    assert calculate_gst(99.99, rate=5) == {"gst": 5.0, "total": 104.99}
    assert calculate_gst(100, rate=18, inclusive=True) == {
        "gst": 15.25,
        "total": 100.0,
    }


def test_calculate_gst_zero_rate():
    assert calculate_gst(500, rate=0) == {"gst": 0.0, "total": 500.0}
    assert calculate_gst(500, rate=0, inclusive=True) == {
        "gst": 0.0,
        "total": 500.0,
    }


@pytest.mark.parametrize(
    ("amount", "rate"),
    [
        (-1, 18),
        (100, -1),
        ("100", 18),
        (100, "18"),
        (True, 18),
        (100, False),
        (float("nan"), 18),
        (float("inf"), 18),
        (100, float("nan")),
        (100, float("inf")),
    ],
)
def test_calculate_gst_invalid_input(amount, rate):
    with pytest.raises(ValueError):
        calculate_gst(amount, rate=rate)


def test_cli_gst_default_rate(capsys):
    result = main(["gst", "1000", "--rate", "18"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "gst=180.0 total=1180.0"


def test_cli_gst_inclusive(capsys):
    result = main(["gst", "1180", "--inclusive"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "gst=180.0 total=1180.0"


def test_cli_gst_negative_amount(capsys):
    result = main(["gst", "-10"])

    assert result == 1
    assert "negative" in capsys.readouterr().err
