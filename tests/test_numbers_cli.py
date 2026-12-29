"""Tests for the `fixit gcd` command."""

from fixit.cli import main


def test_gcd_command_prints_gcd_and_lcm(capsys):
    assert main(["gcd", "12", "18"]) == 0
    assert capsys.readouterr().out == "gcd=6 lcm=36\n"


def test_gcd_command_rejects_non_positive_input(capsys):
    assert main(["gcd", "0", "18"]) == 1
    assert "positive integers" in capsys.readouterr().err


def test_factorial_command_prints_result(capsys):
    assert main(["factorial", "5"]) == 0
    assert capsys.readouterr().out == "120\n"


def test_factorial_command_zero(capsys):
    assert main(["factorial", "0"]) == 0
    assert capsys.readouterr().out == "1\n"


def test_factorial_command_rejects_invalid_input(capsys):
    assert main(["factorial", "-1"]) == 1
    assert "between 0 and 1000" in capsys.readouterr().err