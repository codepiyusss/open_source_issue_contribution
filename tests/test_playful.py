import random

import pytest

from fixit.cli import main
from fixit.playful import leetspeak, nato, scramble_word


def test_normal_input():
    assert leetspeak("leet speak") == "l337 5p34k"


def test_uppercase():
    assert leetspeak("AEIOST") == "431057"


def test_mixed_case():
    assert leetspeak("Hello World!") == "H3ll0 W0rld!"


def test_unchanged_characters():
    assert leetspeak("XYZ123!") == "XYZ123!"


def test_empty_string():
    assert leetspeak("") == ""


def test_invalid_input():
    with pytest.raises(ValueError):
        leetspeak(123)


def test_nato_letters():
    assert nato("abc") == "Alfa Bravo Charlie"
    assert nato("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") == (
        "Alfa Bravo Charlie Delta Echo Foxtrot Golf Hotel India Juliett "
        "Kilo Lima Mike November Oscar Papa Quebec Romeo Sierra Tango "
        "Uniform Victor Whiskey X-ray Yankee Zulu Zero One Two Three Four "
        "Five Six Seven Eight Nine"
    )


def test_nato_mixed_case_digits_and_space():
    assert nato("Ab 9") == "Alfa Bravo / Nine"


def test_nato_empty_string():
    assert nato("") == ""


def test_nato_invalid_character():
    with pytest.raises(ValueError):
        nato("ab!")


def test_nato_command(capsys):
    result = main(["nato", "abc"])

    assert result == 0
    assert capsys.readouterr().out == "Alfa Bravo Charlie\n"


def test_nato_command_rejects_invalid_character(capsys):
    result = main(["nato", "ab!"])
    captured = capsys.readouterr()

    assert result == 1
    assert captured.out == ""
    assert "unsupported character" in captured.err


def test_scramble_word_normal_input():
    result = scramble_word("python", random.Random(42))

    assert sorted(result) == sorted("python")
    assert result != "python"


def test_scramble_word_deterministic_with_seed():
    first = scramble_word("python", random.Random(42))
    second = scramble_word("python", random.Random(42))

    assert first == second


def test_scramble_word_two_distinct_letters():
    for seed in range(20):
        assert scramble_word("ab", random.Random(seed)) == "ba"


def test_scramble_word_repeated_letters():
    assert scramble_word("aaa", random.Random(42)) == "aaa"


def test_scramble_word_single_letter():
    assert scramble_word("a", random.Random(42)) == "a"


def test_scramble_word_preserves_case():
    result = scramble_word("Python", random.Random(7))

    assert sorted(result) == sorted("Python")
    assert result != "Python"


@pytest.mark.parametrize(
    "value",
    ["", "   ", "hello world", "123", "py!", 123, None],
)
def test_scramble_word_invalid_input(value):
    with pytest.raises(ValueError):
        scramble_word(value, random.Random(42))
