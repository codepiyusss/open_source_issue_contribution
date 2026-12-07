from fixit.textutils import (
    convert_case,
    is_palindrome,
    reverse_words,
    slugify,
)

def test_palindrome_empty_string():
    assert is_palindrome("")


def test_palindrome_single_char():
    assert is_palindrome("a")


def test_palindrome_two_letter_non_palindrome():
    assert not is_palindrome("ab")


def test_palindrome_digits():
    assert is_palindrome("12321")
    assert not is_palindrome("12345")
