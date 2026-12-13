import pytest

from fixit.wordtools import remove_duplicate_words


def test_removes_repeated_words_and_keeps_first_occurrence_order():
    assert remove_duplicate_words("to be or not to be") == "to be or not"


def test_comparison_is_case_insensitive_but_keeps_first_spelling():
    assert remove_duplicate_words("Hello hello HELLO world") == "Hello world"


def test_empty_text_returns_empty_string():
    assert remove_duplicate_words("") == ""


def test_non_string_input_raises_value_error():
    with pytest.raises(ValueError):
        remove_duplicate_words(None)


def test_unique_command_prints_result(capsys):
    # Imported here: fixit.cli loads textutils, which needs the dev-only hypothesis package.
    from fixit.cli import main

    assert main(["unique", "to be or not to be"]) == 0
    assert capsys.readouterr().out == "to be or not\n"
