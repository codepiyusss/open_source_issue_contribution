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
