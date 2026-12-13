"""Tests for the `fixit gcd` command."""

from fixit.cli import main


def test_gcd_command_prints_gcd_and_lcm(capsys):
    assert main(["gcd", "12", "18"]) == 0
    assert capsys.readouterr().out == "gcd=6 lcm=36\n"


def test_gcd_command_rejects_non_positive_input(capsys):
    assert main(["gcd", "0", "18"]) == 1
    assert "positive integers" in capsys.readouterr().err
