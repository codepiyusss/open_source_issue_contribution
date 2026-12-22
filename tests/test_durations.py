import pytest

from fixit.cli import main
from fixit.durations import format_duration


def test_format_duration_normal_input():
    assert format_duration(3725) == "1h 2m 5s"


@pytest.mark.parametrize(
    "seconds, expected",
    [
        (0, "0s"),
        (45, "45s"),
        (60, "1m"),
        (90, "1m 30s"),
        (3600, "1h"),
        (3661, "1h 1m 1s"),
        (86400, "24h"),
    ],
)
def test_format_duration_skips_zero_parts(seconds, expected):
    assert format_duration(seconds) == expected


@pytest.mark.parametrize("value", [-1, 1.5, "60", True, None])
def test_format_duration_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        format_duration(value)


def test_cli_duration_normal_input(capsys):
    result = main(["duration", "3725"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "1h 2m 5s"


def test_cli_duration_negative_input_fails(capsys):
    result = main(["duration", "-1"])

    assert result == 1
    assert "must not be negative" in capsys.readouterr().err
