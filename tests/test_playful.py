import pytest
from fixit.playful import leetspeak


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