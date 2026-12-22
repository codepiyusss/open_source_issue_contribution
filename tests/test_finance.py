"""Tests for the interest calculator."""

import pytest

from fixit.cli import main
from fixit.finance import calculate_cagr, calculate_emi, calculate_interest


def test_calculate_interest_simple_normal_input():
    result = calculate_interest(10000, 5, 2)
    assert result == {"interest": 1000.0, "total": 11000.0}


def test_calculate_interest_compound_normal_input():
    result = calculate_interest(10000, 5, 2, compound=True)
    assert result == {"interest": 1025.0, "total": 11025.0}


def test_calculate_interest_zero_rate():
    result = calculate_interest(1000, 0, 5)
    assert result == {"interest": 0.0, "total": 1000.0}


def test_calculate_interest_zero_rate_compound():
    result = calculate_interest(1000, 0, 5, compound=True)
    assert result == {"interest": 0.0, "total": 1000.0}


def test_calculate_interest_zero_years_and_principal():
    assert calculate_interest(1000, 5, 0) == {"interest": 0.0, "total": 1000.0}
    assert calculate_interest(0, 5, 2, compound=True) == {
        "interest": 0.0,
        "total": 0.0,
    }


def test_calculate_interest_rounds_to_two_decimals():
    simple = calculate_interest(1000, 3.333, 1)
    assert simple == {"interest": 33.33, "total": 1033.33}
    compound = calculate_interest(100, 4.25, 1, compound=True)
    assert compound == {"interest": 4.25, "total": 104.25}


@pytest.mark.parametrize(
    "args",
    [
        (-1, 5, 2),
        (1000, -5, 2),
        (1000, 5, -2),
        ("1000", 5, 2),
        (1000, None, 2),
        (1000, 5, True),
        (float("nan"), 5, 2),
        (1000, float("inf"), 2),
        (1000, 5, float("nan")),
    ],
)
def test_calculate_interest_invalid_input_raises_value_error(args):
    with pytest.raises(ValueError):
        calculate_interest(*args)


def test_calculate_interest_compound_overflow_raises_value_error():
    with pytest.raises(ValueError):
        calculate_interest(1000, 1000, 1000, compound=True)


def test_cli_interest_simple(capsys):
    result = main(["interest", "10000", "--rate", "5", "--years", "2"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "interest=1000.0 total=11000.0"


def test_cli_interest_compound(capsys):
    result = main(["interest", "10000", "--rate", "5", "--years", "2", "--compound"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "interest=1025.0 total=11025.0"


def test_cli_interest_negative_principal_fails(capsys):
    result = main(["interest", "-100", "--rate", "5", "--years", "2"])

    assert result == 1
    assert "must not be negative" in capsys.readouterr().err


def test_cli_interest_missing_rate_is_usage_error(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["interest", "10000", "--years", "2"])

    assert exc.value.code == 2
    assert "--rate" in capsys.readouterr().err


def test_calculate_emi_normal_input():
    assert calculate_emi(500000, 8.5, 5) == 10258.27


def test_calculate_emi_zero_rate():
    assert calculate_emi(120000, 0, 1) == 10000.0


def test_calculate_emi_zero_years_raises_value_error():
    with pytest.raises(ValueError):
        calculate_emi(120000, 8.5, 0)


def test_calculate_emi_negative_principal_raises_value_error():
    with pytest.raises(ValueError):
        calculate_emi(-1000, 8.5, 5)


def test_cli_emi_normal_input(capsys):
    result = main(
        ["emi", "--principal", "500000", "--rate", "8.5", "--years", "5"]
    )

    assert result == 0
    assert capsys.readouterr().out.strip() == "emi=10258.27"


def test_cli_emi_zero_rate(capsys):
    result = main(
        ["emi", "--principal", "120000", "--rate", "0", "--years", "1"]
    )

    assert result == 0
    assert capsys.readouterr().out.strip() == "emi=10000.0"


def test_calculate_cagr_normal_input():
    assert calculate_cagr(1000, 2000, 5) == 14.87


def test_calculate_cagr_no_growth_and_decline():
    assert calculate_cagr(1000, 1000, 5) == 0.0
    assert calculate_cagr(2000, 1000, 1) == -50.0


@pytest.mark.parametrize(
    "args",
    [
        (0, 2000, 5),
        (1000, 0, 5),
        (1000, 2000, 0),
        (-1000, 2000, 5),
        (1000, -2000, 5),
        (1000, 2000, -5),
        ("1000", 2000, 5),
        (1000, None, 5),
        (1000, 2000, True),
        (float("nan"), 2000, 5),
        (1000, float("inf"), 5),
        (1000, 2000, float("nan")),
    ],
)
def test_calculate_cagr_invalid_input_raises_value_error(args):
    with pytest.raises(ValueError):
        calculate_cagr(*args)


def test_cli_cagr_normal_input(capsys):
    result = main(["cagr", "1000", "2000", "--years", "5"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "14.87%"


def test_cli_cagr_zero_start_fails(capsys):
    result = main(["cagr", "0", "2000", "--years", "5"])

    assert result == 1
    assert "must be greater than zero" in capsys.readouterr().err


def test_cli_cagr_missing_years_is_usage_error(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["cagr", "1000", "2000"])

    assert exc.value.code == 2
    assert "--years" in capsys.readouterr().err
