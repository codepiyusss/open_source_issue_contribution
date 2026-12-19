import pytest

from fixit.textutils import (
    convert_case,
    is_palindrome,
    reverse_words,
    slugify,
)


def test_simple_palindrome():
    assert is_palindrome("level")


def test_palindrome_ignores_case():
    assert is_palindrome("Level")


def test_palindrome_ignores_punctuation():
    assert is_palindrome("A man, a plan, a canal: Panama")

def test_empty_string():
    assert is_palindrome("")


def test_single_character():
    assert is_palindrome("a")


def test_two_different_characters():
    assert not is_palindrome("ab")


def test_numeric_palindrome():
    assert is_palindrome("12321")

def test_reverse_words_extra_spaces():
    assert reverse_words("hello   world") == "world hello"

def test_slugify_basic():
    assert slugify("Hello World!") == "hello-world"

def test_slugify_punctuation_and_spaces():
    assert slugify("Open Source, Project!") == "open-source-project"

def test_convert_case_snake():
    assert convert_case("snake", "Hello World") == "hello_world"


def test_convert_case_kebab():
    assert convert_case("kebab", "Hello World") == "hello-world"


def test_convert_case_camel():
    assert convert_case("camel", "Hello World") == "helloWorld"


def test_convert_case_pascal():
    assert convert_case("pascal", "Hello World") == "HelloWorld"


def test_convert_case_different_separators():
    assert (
        convert_case("pascal", "  HELLO__world--example ")
        == "HelloWorldExample"
    )


def test_convert_case_empty_text():
    assert convert_case("snake", "") == ""


def test_convert_case_invalid_style():
    with pytest.raises(ValueError, match="Unsupported style: random"):
        convert_case("random", "Hello World")

def test_reverse_words_punctuation():
    """Reverse words while preserving punctuation."""
    # Punctuation stays attached to each word.
    assert reverse_words("Hello, world.") == "world. Hello,"


def test_reverse_words_single_word():
    """Keep a single word unchanged."""
    assert reverse_words("Python") == "Python"


def test_reverse_words_empty_string():
    """Return an empty string for empty input."""
    assert reverse_words("") == ""


def test_reverse_words_hindi():
    """Reverse the order of Hindi words."""
    assert reverse_words("नमस्ते दुनिया") == "दुनिया नमस्ते"
