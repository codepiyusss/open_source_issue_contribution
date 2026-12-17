"""Tests for the percentage helper."""

import pytest

from fixit.cli import main
from fixit.percent import percent_of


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