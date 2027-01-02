"""Tests for the percentage helper."""

import pytest

from fixit.cli import main
from fixit.percent import percent_change, percent_of


def test_percent_of_a_whole_number():
    assert percent_of(15, 200) == 30.0
    assert percent_of(50, 80) == 40.0


def test_percent_with_a_fractional_part():
    assert percent_of(12.5, 80) == 10.0
    assert percent_of(2.5, 40) == 1.0


def test_percent_result_is_rounded_to_two_decimals():
    assert percent_of(1, 3) == 0.03
    assert percent_of(33.333, 100) == 33.33


def test_percent_of_zero():
    assert percent_of(0, 50) == 0.0
    assert percent_of(25, 0) == 0.0


def test_percent_above_one_hundred():
    assert percent_of(150, 60) == 90.0


@pytest.mark.parametrize(
    "part, whole",
    [
        ("15", 200),
        (None, 200),
        (True, 200),
        (15, "200"),
        (float("nan"), 200),
        (float("inf"), 200),
        (15, float("nan")),
    ],
)
def test_invalid_input_raises_value_error(part, whole):
    with pytest.raises(ValueError):
        percent_of(part, whole)


def test_cli_prints_percent_of_whole(capsys):
    result = main(["percent", "15", "200"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "30.0"


def test_cli_rejects_non_numeric_part(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["percent", "abc", "200"])

    assert exc.value.code == 2
    assert "invalid finite_float value" in capsys.readouterr().err


def test_percent_change_increase():
    assert percent_change(80, 100) == 25.0


def test_percent_change_decrease():
    assert percent_change(100, 80) == -20.0


def test_percent_change_no_change():
    assert percent_change(100, 100) == 0.0


def test_percent_change_rounding():
    assert percent_change(3, 4) == 33.33


def test_percent_change_new_value_zero():
    assert percent_change(100, 0) == -100.0


def test_percent_change_old_value_zero():
    with pytest.raises(ValueError):
        percent_change(0, 100)


@pytest.mark.parametrize(
    "old, new",
    [
        ("80", 100),
        (80, "100"),
        (None, 100),
        (True, 100),
        (float("nan"), 100),
        (80, float("inf")),
    ],
)
def test_percent_change_invalid_input(old, new):
    with pytest.raises(ValueError):
        percent_change(old, new)


@pytest.mark.parametrize(
    "old, new, expected",
    [
        ("80", "100", "+25.0%"),
        ("100", "80", "-20.0%"),
        ("100", "100", "+0.0%"),
        ("3", "4", "+33.33%"),
        ("100", "0", "-100.0%"),
    ],
)
def test_cli_percent_change(old, new, expected, capsys):
    result = main(["percent-change", old, new])

    assert result == 0
    assert capsys.readouterr().out.strip() == expected


def test_cli_percent_change_invalid_input(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["percent-change", "abc", "100"])

    assert exc.value.code == 2
    assert "invalid finite_float value" in capsys.readouterr().err
