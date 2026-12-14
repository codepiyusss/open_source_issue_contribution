"""Tests for the rot13 command."""

import pytest

from fixit.cli import main
from fixit.rot13 import rot13


def test_rot13_shifts_letters():
    assert rot13("Hello") == "Uryyb"


def test_rot13_keeps_case_and_other_characters():
    assert rot13("Hello, World! 123") == "Uryyb, Jbeyq! 123"


def test_rot13_twice_gives_original_text():
    assert rot13(rot13("Fixit 42!")) == "Fixit 42!"


def test_rot13_empty_string():
    assert rot13("") == ""


def test_rot13_rejects_non_string_input():
    with pytest.raises(ValueError):
        rot13(123)


def test_rot13_command_prints_shifted_text(capsys):
    assert main(["rot13", "Hello"]) == 0
    assert capsys.readouterr().out == "Uryyb\n"
