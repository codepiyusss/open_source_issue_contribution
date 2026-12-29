"""Helpers for working with the words in a piece of text."""

import textwrap
from collections import Counter
import re 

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


def acronym(phrase: str) -> str:
    """Build an acronym from the first letter of every word.

    Words are separated by any whitespace, so extra spaces are ignored.
    Every letter is upper-cased. An empty phrase gives an empty string.

    Raises:
        ValueError: if phrase is not a string.

    Example:
        acronym("portable network graphics") returns "PNG".
        acronym("  as soon   as possible ") returns "ASAP".
    """
    if not isinstance(phrase, str):
        raise ValueError("phrase must be a string")

    return "".join(word[0].upper() for word in phrase.split())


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


def character_frequencies(text: str) -> list[tuple[str, int]]:
    """Count how often each letter or digit appears in text.

    Case is ignored, as are spaces and punctuation. Returns a list
    of ``(character, count)`` pairs, most frequent first, with ties
    in alphabetical order.

    Raises:
        ValueError: if text is not a string, or contains no letters
        or digits.

    Example:
        character_frequencies("hello") returns
        [("l", 2), ("e", 1), ("h", 1), ("o", 1)].
    """
    if not isinstance(text, str):
        raise ValueError("text must be a string")

    counts = Counter(ch for ch in text.lower() if ch.isalnum())
    if not counts:
        raise ValueError("text must contain at least one letter or digit")
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


def reading_time(text: str, wpm: int = 200) -> int:
    """Estimate the reading time in minutes for a piece of text."""
    if not isinstance(text, str):
        raise ValueError("text must be a string")  # noqa: TRY004

    if not isinstance(wpm, int) or isinstance(wpm, bool) or wpm <= 0:
        raise ValueError("wpm must be a positive integer")

    words = text.split()

    if not words:
        return 0

    return max(1, (len(words) + wpm - 1) // wpm)


def wrap_text(text: str, width: int = 40) -> str:
    """Wrap text so that each line fits within the specified width.

    Raises:
        ValueError: if text is not a string or width is less than 5
        or is not an integer.
    """
    if not isinstance(text, str):
        raise ValueError("text must be a string")  # noqa: TRY004

    if not isinstance(width, int) or isinstance(width, bool) or width < 5:
        raise ValueError("width must be an integer of at least 5")

    return textwrap.fill(text, width=width)


def longest(text: str) -> str:
    """Find the longest word in a sentence.

    Punctuation is removed and words are separated by whitespace. If multiple
    words have the same length, the first one encountered is returned. The result
    is formatted as ``word (length)``. If the text contains no words, returns
    ``(0)``.

    Args:
        text: The sentence to analyze.

    Returns:
        A string in the format ``word (length)`` or ``(0)`` if no words found.

    Raises:
        TypeError: If text is not a string.

    Example:
        >>> longest("I love programming")
        'programming (11)'
        >>> longest("!!! ... ???")
        '(0)'
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    # Remove punctuation and underscores, replace with spaces
    cleaned_text = re.sub(r"[^\w\s]|_", " ", text)
    words = cleaned_text.split()

    if not words:
        return "(0)"

    # Find the longest word (first one if there's a tie)
    longest_word = words[0]
    for word in words[1:]:
        if len(word) > len(longest_word):
            longest_word = word

    return f"{longest_word} ({len(longest_word)})"

