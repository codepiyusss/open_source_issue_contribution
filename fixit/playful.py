"""Playful text translations."""

import re

_VOWELS = "aeiou"
_LEADING_CONSONANTS = re.compile(r"^([^aeiou]+)(.*)$", re.DOTALL)


def _pig_latin_word(word: str) -> str:
    if word[0] in _VOWELS:
        return word + "way"
    consonants, rest = _LEADING_CONSONANTS.match(word).groups()
    return rest + consonants + "ay"


def pig_latin(text: str) -> str:
    """Translate ``text`` to pig latin.

    A word starting with a vowel gets ``way`` added. Otherwise the
    leading consonants move to the end of the word and ``ay`` is
    added. The output is lower case, and words are separated by
    single spaces.

    Example:
        pig_latin("pig latin") returns "igpay atinlay".

    Raises:
        ValueError: If ``text`` is not a non-empty string.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Error: text must be a non-empty string")
    return " ".join(_pig_latin_word(word) for word in text.lower().split())
