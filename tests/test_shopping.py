"""Tests for the bill splitter, GST and discount calculators."""

import pytest
from fixit import shopping
from fixit.cli import main
from fixit.shopping import apply_discount, calculate_gst, split_bill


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


def test_apply_discount_normal_input():
    result = apply_discount(1200, 25)
    assert result == {"final": 900.0, "saved": 300.0}


def test_apply_discount_rounds_to_two_decimals():
    result = apply_discount(10, 33.333)
    assert result == {"final": 6.67, "saved": 3.33}


@pytest.mark.parametrize(
    ("price", "discount_percent", "expected"),
    [
        (0, 0, {"final": 0.0, "saved": 0.0}),
        (100, 0, {"final": 100.0, "saved": 0.0}),
        (100, 100, {"final": 0.0, "saved": 100.0}),
    ],
)
def test_apply_discount_boundaries(price, discount_percent, expected):
    assert apply_discount(price, discount_percent) == expected


@pytest.mark.parametrize(
    "kwargs",
    [
        {"price": -1, "discount_percent": 10},
        {"price": 100, "discount_percent": -1},
        {"price": 100, "discount_percent": 100.1},
        {"price": "100", "discount_percent": 10},
        {"price": 100, "discount_percent": "10"},
        {"price": True, "discount_percent": 10},
        {"price": float("nan"), "discount_percent": 10},
        {"price": float("inf"), "discount_percent": 10},
        {"price": 100, "discount_percent": float("nan")},
        {"price": 100, "discount_percent": float("inf")},
    ],
)
def test_apply_discount_invalid_input(kwargs):
    with pytest.raises(ValueError):
        apply_discount(**kwargs)


def test_cli_prints_discount(capsys):
    result = main(["discount", "1200", "25"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "final=900.0 saved=300.0"


def test_cli_discount_rounds_to_two_decimals(capsys):
    result = main(["discount", "10", "33.333"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "final=6.67 saved=3.33"


@pytest.mark.parametrize(
    ("args", "message"),
    [
        (["-5", "10"], "Price must not be negative"),
        (["100", "-1"], "Discount must be between 0 and 100"),
        (["100", "101"], "Discount must be between 0 and 100"),
    ],
)
def test_cli_discount_rejects_out_of_range(capsys, args, message):
    result = main(["discount", *args])

    assert result == 1
    assert message in capsys.readouterr().err


def test_cli_discount_rejects_non_numeric(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["discount", "abc", "10"])

    assert exc.value.code == 2
    assert "invalid finite_float value" in capsys.readouterr().err
def test_calculate_fuel_cost():
    result = shopping.calculate_fuel_cost(300, 15, 100)

    assert result == {"liters": 20.0, "cost": 2000.0}


def test_calculate_fuel_cost_fractional():
    result = shopping.calculate_fuel_cost(100, 20, 90)

    assert result == {"liters": 5.0, "cost": 450.0}


@pytest.mark.parametrize(
    "distance, mileage, price",
    [
        (0, 15, 100),
        (-300, 15, 100),
        (300, 0, 100),
        (300, -15, 100),
        (300, 15, 0),
        (300, 15, -100),
    ],
)
def test_calculate_fuel_cost_rejects_invalid_inputs(
    distance, mileage, price
):
    with pytest.raises(ValueError):
        shopping.calculate_fuel_cost(distance, mileage, price)