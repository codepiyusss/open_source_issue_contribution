"""Tests for the password strength checker."""

import pytest

from fixit.cli import main
from fixit.strength import check_strength


@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc123", (1, "Weak")),
        ("", (0, "Weak")),
        ("a" * 7, (0, "Weak")),
        ("a" * 8, (1, "Weak")),
        ("abcdefgh1", (2, "Fair")),
        ("Abcdefgh1", (3, "Fair")),
        ("Abcdefgh1!", (4, "Good")),
        ("Abcdefghij1!", (5, "Strong")),
    ],
)
def test_check_strength_returns_score_and_label(password, expected):
    assert check_strength(password) == expected


def test_check_strength_length_thresholds():
    assert check_strength("a" * 11) == (1, "Weak")
    assert check_strength("a" * 12) == (2, "Fair")


def test_check_strength_case_requires_both_upper_and_lower():
    assert check_strength("abcdefgh") == (1, "Weak")
    assert check_strength("ABCDEFGH") == (1, "Weak")
    assert check_strength("Abcdefgh") == (2, "Fair")


def test_check_strength_symbol_must_be_punctuation():
    assert check_strength("abcdefg!") == (2, "Fair")
    assert check_strength("abcdefg ") == (1, "Weak")


def test_check_strength_does_not_print(capsys):
    check_strength("Abcdefghij1!")

    assert capsys.readouterr().out == ""


@pytest.mark.parametrize(
    "invalid", [None, 12345678, b"Abcdefgh1!", ["Abcdefgh1!"], True]
)
def test_check_strength_rejects_non_strings(invalid):
    with pytest.raises(ValueError):
        check_strength(invalid)


def test_strength_command_prints_score_and_label(capsys):
    result = main(["strength", "abc123"])

    assert result == 0
    assert capsys.readouterr().out == "score=1/5 Weak\n"


def test_strength_command_does_not_log_password(capsys):
    password = "SuperSecret1!"

    result = main(["-v", "strength", password])
    captured = capsys.readouterr()

    assert result == 0
    assert captured.out == "score=5/5 Strong\n"
    assert password not in captured.out
    assert password not in captured.err
