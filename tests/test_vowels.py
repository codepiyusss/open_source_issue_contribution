
import pytest

from fixit.vowels import count_vowels_consonants


def test_normal_input():
    assert count_vowels_consonants("Open Source") == (5, 5)


def test_case_insensitive():
    assert count_vowels_consonants("HELLO") == (2, 3)


def test_only_vowels():
    assert count_vowels_consonants("aeiou") == (5, 0)


def test_only_consonants():
    assert count_vowels_consonants("bcdf") == (0, 4)


def test_ignore_digits_and_punctuation():
    assert count_vowels_consonants("Hello123!!!") == (2, 3)


def test_empty_string():
    assert count_vowels_consonants("") == (0, 0)


def test_invalid_input():
    with pytest.raises(ValueError):
        count_vowels_consonants(123)
