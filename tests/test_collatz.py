"""Tests for the Collatz sequence helper and the `fixit collatz` command."""

import pytest

from fixit.cli import main
from fixit.numbers import collatz_sequence


def test_collatz_sequence_of_six():
    assert collatz_sequence(6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]


def test_collatz_sequence_of_one_is_just_one():
    assert collatz_sequence(1) == [1]


@pytest.mark.parametrize("n", [0, -4, 2.5, True])
def test_collatz_sequence_rejects_invalid_input(n):
    with pytest.raises(ValueError):
        collatz_sequence(n)


def test_collatz_command_prints_sequence(capsys):
    assert main(["collatz", "6"]) == 0
    assert capsys.readouterr().out == "6 3 10 5 16 8 4 2 1\n"


def test_collatz_command_rejects_zero(capsys):
    assert main(["collatz", "0"]) == 1
    assert "positive integers" in capsys.readouterr().err
