"""Tests for the Celsius to Fahrenheit table."""

from fixit.cli import main
from fixit.tables import celsius_to_fahrenheit_table


def test_table_with_zero():
    assert celsius_to_fahrenheit_table(0, 0, 1) == "0C = 32.00F"


def test_table_with_positive_temperature():
    assert celsius_to_fahrenheit_table(10, 10, 1) == "10C = 50.00F"


def test_table_with_negative_temperature():
    assert celsius_to_fahrenheit_table(-10, -10, 1) == "-10C = 14.00F"


def test_table_with_multiple_temperatures():
    result = celsius_to_fahrenheit_table(0, 3, 1)

    assert result == (
        "0C = 32.00F , 1C = 33.80F , "
        "2C = 35.60F , 3C = 37.40F"
    )


def test_table_with_custom_step():
    result = celsius_to_fahrenheit_table(0, 6, 2)

    assert result == (
        "0C = 32.00F , 2C = 35.60F , 4C = 39.20F , 6C = 42.80F"
    )


def test_table_with_zero_step():
    result = celsius_to_fahrenheit_table(0, 2, 0)

    assert result == (
        "0C = 32.00F , 1C = 33.80F , 2C = 35.60F"
    )


def test_table_with_negative_step():
    result = celsius_to_fahrenheit_table(0, 2, -1)

    assert result == (
        "0C = 32.00F , 1C = 33.80F , 2C = 35.60F"
    )


def test_table_with_descending_range():
    result = celsius_to_fahrenheit_table(3, 0, 1)

    assert result == (
        "3C = 37.40F , 2C = 35.60F , "
        "1C = 33.80F , 0C = 32.00F"
    )


def test_table_with_equal_start_and_end():
    assert celsius_to_fahrenheit_table(5, 5, 2) == "5C = 41.00F"


def test_table_with_decimal_endpoints():
    result = celsius_to_fahrenheit_table(1.5, 4.5, 1)

    assert result == (
        "1.5C = 34.70F , 2.5C = 36.50F , "
        "3.5C = 38.30F , 4.5C = 40.10F"
    )


def test_table_rounds_fahrenheit_to_two_decimal_places():
    assert celsius_to_fahrenheit_table(1, 1, 1) == "1C = 33.80F"


def test_cli_table_with_default_step(capsys):
    result = main(["temp-table", "0", "2"])

    assert result == 0
    assert capsys.readouterr().out == (
        "0C = 32.00F , 1C = 33.80F , 2C = 35.60F\n"
    )


def test_cli_table_with_custom_step(capsys):
    result = main(["temp-table", "0", "4", "--step", "2"])

    assert result == 0
    assert capsys.readouterr().out == (
        "0C = 32.00F , 2C = 35.60F , 4C = 39.20F\n"
    )


def test_cli_table_with_equal_endpoints(capsys):
    result = main(["temp-table", "5", "5"])

    assert result == 0
    assert capsys.readouterr().out == "5C = 41.00F\n"


def test_cli_table_with_descending_range(capsys):
    result = main(["temp-table", "3", "0"])

    assert result == 0
    assert capsys.readouterr().out == (
        "3C = 37.40F , 2C = 35.60F , "
        "1C = 33.80F , 0C = 32.00F\n"
    )
