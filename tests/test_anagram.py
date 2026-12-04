import pytest

from fixit.cli import main
from fixit.textutils import is_anagram


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("listen", "silent"),
        ("evil", "vile"),
        ("Listen", "SILENT"),
        ("dormitory", "dirty room"),
        ("The eyes", "They see"),
        ("a gentleman", "elegant  man"),
    ],
)
def test_is_anagram_true(first, second):
    assert is_anagram(first, second)


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("hello", "world"),
        ("abc", "abcd"),
        ("aab", "abb"),
        ("rat", "car"),
    ],
)
def test_is_anagram_false(first, second):
    assert not is_anagram(first, second)


def test_is_anagram_same_word():
    assert is_anagram("stop", "stop")


def test_is_anagram_empty_strings():
    assert is_anagram("", "")


def test_is_anagram_only_spaces_equals_empty():
    assert is_anagram("   ", "")


def test_is_anagram_empty_and_word():
    assert not is_anagram("", "a")


def test_is_anagram_keeps_punctuation_and_digits():
    assert is_anagram("a1!", "!1a")
    assert not is_anagram("a1", "a2")


def test_is_anagram_is_symmetric():
    assert is_anagram("silent", "listen") == is_anagram("listen", "silent")


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ("listen", "silent", "True"),
        ("Dormitory", "dirty room", "True"),
        ("hello", "world", "False"),
    ],
)
def test_anagram_command(capsys, first, second, expected):
    result = main(["anagram", first, second])

    assert result == 0
    assert capsys.readouterr().out.strip() == expected


def test_anagram_command_needs_two_arguments(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["anagram", "listen"])

    assert exc.value.code == 2
    assert "second" in capsys.readouterr().err
