import pytest

from fixit.wordtools import remove_duplicate_words, sort_words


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


def test_sort_words_is_alphabetical_and_case_insensitive():
    assert sort_words("banana apple Cherry") == "apple banana Cherry"


def test_sort_words_by_length_breaks_ties_alphabetically():
    assert sort_words("ccc a bb aa", by_length=True) == "a aa bb ccc"


def test_sort_words_reverse_flips_order():
    assert sort_words("banana apple cherry", reverse=True) == "cherry banana apple"


def test_sort_words_splits_on_any_whitespace_and_collapses_spacing():
    assert sort_words("  pear\tfig \n apple ") == "apple fig pear"


def test_sort_words_empty_text_returns_empty_string():
    assert sort_words("   ") == ""


def test_sort_words_non_string_input_raises_value_error():
    with pytest.raises(ValueError):
        sort_words(None)


def test_sort_words_command_prints_result(capsys):
    from fixit.cli import main

    assert main(["sort-words", "banana apple cherry"]) == 0
    assert capsys.readouterr().out == "apple banana cherry\n"
