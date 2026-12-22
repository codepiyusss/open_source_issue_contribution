
def count_vowels_consonants(text: str) -> tuple[int, int]:
    """Count vowels and consonants in a text.

    Ignore spaces, digits, and punctuation.
    The count is case-insensitive.

    Args:
        text: The input text.

    Returns:
        A tuple containing (vowels, consonants).

    Raises:
        ValueError: If the input is not a string.
    """
    if not isinstance(text, str):
        raise ValueError("Input must be a string")

    vowels = 0
    consonants = 0

    for char in text.lower():
        if char.isalpha():
            if char in "aeiou":
                vowels += 1
            else:
                consonants += 1

    return vowels, consonants
