"""Tests for the mean, median and mode helper."""

import pytest

from fixit.cli import main
from fixit.stats import describe


def test_describe_hint_example():
    assert describe([1, 2, 2, 3, 10]) == {
        "mean": 3.6,
        "median": 2.0,
        "mode": 2.0,
    }


def test_describe_even_count_averages_middle_values():
    assert describe([1, 2, 3, 4]) == {
        "mean": 2.5,
        "median": 2.5,
        "mode": 1.0,
    }


def test_describe_mode_tie_uses_smallest_value():
    assert describe([3, 3, 1, 1, 2])["mode"] == 1.0


def test_describe_single_value():
    assert describe([7]) == {"mean": 7.0, "median": 7.0, "mode": 7.0}


def test_describe_negative_numbers():
    assert describe([-5, -1, -3]) == {
        "mean": -3.0,
        "median": -3.0,
        "mode": -5.0,
    }


@pytest.mark.parametrize(
    "numbers",
    [
        [],
        [1, "2"],
        [1, None],
        [True, 2],
        [1, float("nan")],
        [1, float("inf")],
    ],
)
def test_describe_invalid_input_raises_value_error(numbers):
    with pytest.raises(ValueError):
        describe(numbers)


def test_cli_prints_mean_median_mode(capsys):
    result = main(["stats", "1", "2", "2", "3", "10"])

    assert result == 0
    assert capsys.readouterr().out == "mean=3.6 median=2.0 mode=2.0\n"


def test_cli_rejects_non_numeric_input(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["stats", "1", "abc"])

    assert exc.value.code == 2
    assert "invalid finite_float value" in capsys.readouterr().err
