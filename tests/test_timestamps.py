"""Tests for the Unix timestamp converter."""

import pytest

from fixit.cli import main
from fixit.timestamps import format_timestamp


def test_format_timestamp_epoch():
    assert format_timestamp(0) == "1970-01-01 00:00:00 UTC"


def test_format_timestamp_example():
    assert format_timestamp(1700000000) == "2023-11-14 22:13:20 UTC"


def test_format_timestamp_leap_day():
    assert format_timestamp(951782400) == "2000-02-29 00:00:00 UTC"


def test_format_timestamp_out_of_range():
    with pytest.raises(ValueError):
        format_timestamp(10**20)


@pytest.mark.parametrize("value", [True, False, "1700000000", 1.5, None])
def test_format_timestamp_invalid_type_raises_value_error(value):
    with pytest.raises(ValueError):
        format_timestamp(value)


def test_cli_timestamp(capsys):
    exit_code = main(["timestamp", "1700000000"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out.strip() == "2023-11-14 22:13:20 UTC"


def test_cli_timestamp_out_of_range(capsys):
    exit_code = main(["timestamp", str(10**20)])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "timestamp out of range" in captured.err
