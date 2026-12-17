"""Tests for the `fixit armstrong` command."""

from fixit.cli import main


def test_armstrong_command_prints_true(capsys):
    assert main(["armstrong", "153"]) == 0
    assert capsys.readouterr().out == "True\n"


def test_armstrong_command_prints_false(capsys):
    assert main(["armstrong", "100"]) == 0
    assert capsys.readouterr().out == "False\n"


def test_armstrong_command_rejects_negative_input(capsys):
    assert main(["armstrong", "-5"]) == 1
    assert "non-negative" in capsys.readouterr().err
