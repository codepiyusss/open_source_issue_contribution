"""Helpers for working with the words in a piece of text."""


def remove_duplicate_words(text: str) -> str:
    """Remove repeated words, keeping the first occurrence and the original order.

    Words are compared case-insensitively, but each kept word is printed
    exactly as it first appeared. Words are separated by single spaces.

    Raises:
        ValueError: if text is not a string.

    Example:
        remove_duplicate_words("to be or not to be") returns "to be or not".
        remove_duplicate_words("Hello hello HELLO") returns "Hello".
    """
    if not isinstance(text, str):
        raise ValueError("text must be a string")

    seen = set()
    kept = []
    for word in text.split():
        key = word.casefold()
        if key not in seen:
            seen.add(key)
            kept.append(word)
    return " ".join(kept)


def sort_words(text: str, by_length: bool = False, reverse: bool = False) -> str:
    """Sort the words of a sentence and return them joined by single spaces.

    By default words are sorted alphabetically and case-insensitively. With
    ``by_length`` they are sorted by length, with ties sorted alphabetically.
    With ``reverse`` the final order is flipped. Words are separated by any
    whitespace.

    Raises:
        ValueError: if text is not a string.

    Example:
        sort_words("banana apple cherry") returns "apple banana cherry".
        sort_words("ccc a bb", by_length=True) returns "a bb ccc".
    """
    if not isinstance(text, str):
        raise ValueError("text must be a string")

    words = text.split()
    if by_length:
        words.sort(key=lambda word: (len(word), word.casefold()))
    else:
        words.sort(key=str.casefold)
    if reverse:
        words.reverse()
    return " ".join(words)
