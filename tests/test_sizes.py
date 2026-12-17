"""Tests for the data size formatter."""

import pytest

from fixit.cli import main
from fixit.sizes import format_size


@pytest.mark.parametrize(
    "num_bytes, expected",
    [
        (0, "0 B"),
        (512, "512 B"),
        (1023, "1023 B"),
        (1024, "1.00 KB"),
        (1536, "1.50 KB"),
        (1024**2, "1.00 MB"),
        (3 * 1024**2 // 2, "1.50 MB"),
        (1024**3, "1.00 GB"),
        (1024**4, "1.00 TB"),
        (1024**5, "1024.00 TB"),
    ],
)
def test_format_size(num_bytes, expected):
    assert format_size(num_bytes) == expected


def test_format_size_very_large_integer_does_not_overflow():
    result = format_size(10**400)

    assert result.endswith(" TB")
    assert result == f"{5**40 * 10**360}.00 TB"


@pytest.mark.parametrize(
    "num_bytes", [-1, -1024, -0.5, 1.5, "1024", None, True, False]
)
def test_invalid_input_raises_value_error(num_bytes):
    with pytest.raises(ValueError):
        format_size(num_bytes)


def test_cli_prints_formatted_size(capsys):
    result = main(["bytes", "1536"])

    assert result == 0
    assert capsys.readouterr().out == "1.50 KB\n"


def test_cli_prints_whole_bytes(capsys):
    result = main(["bytes", "512"])

    assert result == 0
    assert capsys.readouterr().out == "512 B\n"


def test_cli_rejects_negative_input(capsys):
    result = main(["bytes", "-5"])

    assert result == 1
    assert "non-negative" in capsys.readouterr().err
