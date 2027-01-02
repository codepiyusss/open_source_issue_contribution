"""Tests for the interest calculator."""

import pytest

from fixit.cli import main
from fixit.finance import (
    calculate_emi,
    calculate_fd,
    calculate_future_cost,
    calculate_interest,
    calculate_sip,
)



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


def test_calculate_sip_normal_input():
    assert calculate_sip(5000, 12, 10) == {
        "invested": 600000.0,
        "value": 1161695.38,
        "gain": 561695.38,
    }


def test_calculate_sip_another_normal_input():
    assert calculate_sip(1000, 10, 5) == {
        "invested": 60000.0,
        "value": 78082.38,
        "gain": 18082.38,
    }


def test_calculate_sip_zero_rate():
    assert calculate_sip(2500, 0, 3) == {
        "invested": 90000.0,
        "value": 90000.0,
        "gain": 0.0,
    }


def test_calculate_sip_zero_years_and_amount():
    assert calculate_sip(5000, 12, 0) == {
        "invested": 0.0,
        "value": 0.0,
        "gain": 0.0,
    }
    assert calculate_sip(0, 12, 5) == {
        "invested": 0.0,
        "value": 0.0,
        "gain": 0.0,
    }


@pytest.mark.parametrize(
    "args",
    [
        (-100, 12, 10),
        (5000, -1, 10),
        (5000, 12, -5),
        ("5000", 12, 10),
        (5000, None, 10),
        (5000, 12, True),
        (float("nan"), 12, 10),
        (5000, float("inf"), 10),
        (5000, 12, float("nan")),
    ],
)
def test_calculate_sip_invalid_input_raises_value_error(args):
    with pytest.raises(ValueError):
        calculate_sip(*args)


def test_calculate_sip_overflow_raises_value_error():
    with pytest.raises(ValueError):
        calculate_sip(5000, 1000, 1000)


def test_cli_sip_normal_input(capsys):
    result = main(["sip", "5000", "--rate", "12", "--years", "10"])

    assert result == 0
    assert (
        capsys.readouterr().out.strip()
        == "invested=600000.00 value=1161695.38 gain=561695.38"
    )


def test_cli_sip_zero_rate(capsys):
    result = main(["sip", "2500", "--rate", "0", "--years", "3"])

    assert result == 0
    assert (
        capsys.readouterr().out.strip()
        == "invested=90000.00 value=90000.00 gain=0.00"
    )


def test_cli_sip_negative_amount_fails(capsys):
    result = main(["sip", "-500", "--rate", "12", "--years", "10"])

    assert result == 1
    assert "must not be negative" in capsys.readouterr().err


def test_cli_sip_missing_rate_is_usage_error(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["sip", "5000", "--years", "10"])

    assert exc.value.code == 2
    assert "--rate" in capsys.readouterr().err



def test_calculate_fd_normal_input():
    assert calculate_fd(10000, 4, 0.25) == {
        "maturity": 10100.0,
        "interest": 100.0,
    }


def test_calculate_fd_another_normal_input():
    assert calculate_fd(10000, 4, 1) == {
        "maturity": 10406.04,
        "interest": 406.04,
    }


def test_calculate_fd_zero_rate():
    assert calculate_fd(20000, 0, 1) == {
        "maturity": 20000.0,
        "interest": 0.0,
    }


@pytest.mark.parametrize(
    "args",
    [
        (-10000, 4, 3),
        (10000, -4, 3),
        (10000, 4, -3),
        (0, 4, 3),
        (10000, 4, 0),
        ("10000", 4, 3),
        (10000, None, 3),
        (10000, 4, True),
        (float("nan"), 4, 3),
        (10000, float("inf"), 3),
        (10000, 4, float("nan")),
    ],
)
def test_calculate_fd_invalid_input_raises_value_error(args):
    with pytest.raises(ValueError):
        calculate_fd(*args)


def test_calculate_fd_overflow_raises_value_error():
    with pytest.raises(ValueError):
        calculate_fd(10000, 1000, 1000)


def test_cli_fd_normal_input(capsys):
    result = main(["fd", "10000", "--rate", "4", "--years", "1"])

    assert result == 0
    assert (
        capsys.readouterr().out.strip()
        == "maturity=10406.04 interest=406.04"
    )


def test_cli_fd_zero_rate(capsys):
    result = main(["fd", "20000", "--rate", "0", "--years", "1"])

    assert result == 0
    assert (
        capsys.readouterr().out.strip()
        == "maturity=20000.00 interest=0.00"
    )


def test_cli_fd_negative_principal_fails(capsys):
    result = main(["fd", "-10000", "--rate", "4", "--years", "3"])

    assert result == 1
    assert "must not be negative" in capsys.readouterr().err


def test_cli_fd_missing_rate_is_usage_error(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["fd", "10000", "--years", "3"])

    assert exc.value.code == 2
    assert "--rate" in capsys.readouterr().err

def test_calculate_future_cost():
    result = calculate_future_cost(100000, 6, 10)

    assert result == 179084.77

def test_calculate_future_cost_zero_rate():
    result = calculate_future_cost(1000, 0, 5)

    assert result == 1000.0


def test_calculate_future_cost_negative_amount():
    with pytest.raises(ValueError):
        calculate_future_cost(-1000, 6, 5)