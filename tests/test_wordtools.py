import pytest

from fixit.wordtools import (
    acronym,
    character_frequencies,
    remove_duplicate_words,
    sort_words,
    wrap_text,
    longest,
)


def test_removes_repeated_words_and_keeps_first_occurrence_order():
    assert remove_duplicate_words("to be or not to be") == "to be or not"


def test_comparison_is_case_insensitive_but_keeps_first_spelling():
    assert remove_duplicate_words("Hello hello HELLO world") == "Hello world"


def test_empty_text_returns_empty_string():
    assert remove_duplicate_words("") == ""


def test_non_string_input_raises_value_error():
    with pytest.raises(ValueError):
        remove_duplicate_words(None)

def test_longest_with_equal_length_words():
    assert longest("apple grape") == "apple (5)"

def test_longest_with_only_punctuation():
    assert longest("!!! ... ???") == "(0)"

def test_longest_with_multiple_spaces():
    assert longest("I    love    programming") == "programming (11)"

def test_longest_with_wrong_type():
    with pytest.raises(TypeError):
        longest(123)


def test_longest_command_prints_result(capsys):
    from fixit.cli import main

    assert main(["longest", "I love programming"]) == 0
    assert capsys.readouterr().out == "programming (11)\n"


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


def test_character_frequencies_hello_example():
    assert character_frequencies("hello") == [
        ("l", 2),
        ("e", 1),
        ("h", 1),
        ("o", 1),
    ]


def test_character_frequencies_ignores_case_spaces_and_punctuation():
    assert character_frequencies("Hello, World! 1") == [
        ("l", 3),
        ("o", 2),
        ("1", 1),
        ("d", 1),
        ("e", 1),
        ("h", 1),
        ("r", 1),
        ("w", 1),
    ]


def test_character_frequencies_counts_digits_and_breaks_ties_alphabetically():
    assert character_frequencies("a1A1") == [("1", 2), ("a", 2)]


@pytest.mark.parametrize("text", ["", "   ", "!!!"])
def test_character_frequencies_without_letters_or_digits_raises(text):
    with pytest.raises(ValueError, match="at least one letter or digit"):
        character_frequencies(text)


def test_character_frequencies_non_string_input_raises_value_error():
    with pytest.raises(ValueError, match="text must be a string"):
        character_frequencies(None)


def test_char_freq_command_prints_result(capsys):
    from fixit.cli import main

    assert main(["char-freq", "hello"]) == 0
    assert capsys.readouterr().out == "l: 2\ne: 1\nh: 1\no: 1\n"


def test_acronym_uses_first_letter_of_every_word_in_upper_case():
    assert acronym("portable network graphics") == "PNG"


def test_acronym_ignores_extra_spaces():
    assert acronym("  as soon   as possible ") == "ASAP"


def test_acronym_empty_phrase_returns_empty_string():
    assert acronym("") == ""
    assert acronym("   ") == ""


def test_acronym_non_string_input_raises_value_error():
    with pytest.raises(ValueError):
        acronym(None)


def test_acronym_command_prints_result(capsys):
    from fixit.cli import main

    assert main(["acronym", "portable network graphics"]) == 0
    assert capsys.readouterr().out == "PNG\n"


def test_wrap_text_wraps_at_given_width():
    assert wrap_text("This is a sentence that needs wrapping", width=15) == (
        "This is a\nsentence that\nneeds wrapping"
    )


def test_wrap_text_uses_default_width():
    text = "This is a short sentence."
    assert wrap_text(text) == text


def test_wrap_text_empty_string_returns_empty_string():
    assert wrap_text("") == ""


def test_wrap_text_rejects_width_below_five():
    with pytest.raises(ValueError):
        wrap_text("Hello world", width=4)


def test_wrap_text_non_string_input_raises_value_error():
    with pytest.raises(ValueError):
        wrap_text(None)


def test_wrap_command_prints_wrapped_result(capsys):
    from fixit.cli import main

    assert main(["wrap", "This is a sentence that needs wrapping", "--width", "15"]) == 0
    assert capsys.readouterr().out == "This is a\nsentence that\nneeds wrapping\n"
