import pytest

from fixit.words import number_to_words


@pytest.mark.parametrize(
    "number, expected",
    [
        (0, "zero"),
        (1, "one"),
        (19, "nineteen"),
        (20, "twenty"),
        (21, "twenty-one"),
        (80, "eighty"),
        (99, "ninety-nine"),
        (100, "one hundred"),
        (305, "three hundred five"),
        (347, "three hundred forty-seven"),
        (999, "nine hundred ninety-nine"),
        (1000, "one thousand"),
        (1204, "one thousand two hundred four"),
        (45678, "forty-five thousand six hundred seventy-eight"),
        (
            999999,
            "nine hundred ninety-nine thousand nine hundred ninety-nine",
        ),
    ],
)
def test_number_to_words(number, expected):
    assert number_to_words(number) == expected


@pytest.mark.parametrize(
    "number",
    [-1, 1000000, 1.5, "123", True],
)
def test_number_to_words_invalid_input(number):
    with pytest.raises(ValueError):
        number_to_words(number)