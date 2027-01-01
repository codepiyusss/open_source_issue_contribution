import pytest

from fixit.cli import main
from fixit.playful import leetspeak, nato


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
