"""Word-based text helpers."""


def acronym(phrase: str) -> str:
    """Return the upper-case first letter of every word in a phrase.

    Extra spaces are ignored, and an empty phrase gives an empty string.

    >>> acronym('portable network graphics')
    'PNG'
    """
    if not isinstance(phrase, str):
        raise ValueError("phrase must be a string")
    return "".join(word[0].upper() for word in phrase.split())
