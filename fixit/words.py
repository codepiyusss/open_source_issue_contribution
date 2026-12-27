_ONES = [
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
]

_TENS = [
    "",
    "",
    "twenty",
    "thirty",
    "forty",
    "fifty",
    "sixty",
    "seventy",
    "eighty",
    "ninety",
]


def _under_100(number: int) -> str:
    if number < 20:
        return _ONES[number]

    tens, ones = divmod(number, 10)

    if ones == 0:
        return _TENS[tens]

    return f"{_TENS[tens]}-{_ONES[ones]}"

def _under_1000(number: int) -> str:
    if number < 100:
        return _under_100(number)

    hundreds, remainder = divmod(number, 100)

    result = f"{_ONES[hundreds]} hundred"

    if remainder > 0:
        result += f" {_under_100(remainder)}"

    return result

def number_to_words(number: int) -> str:
    if(
            isinstance(number, bool)
            or not isinstance(number, int)
            or not 0 <= number <= 999999
        ):
            raise ValueError("Number must be an integer between 0 and 999999")
    if number < 1000:
        return _under_1000(number)

    thousands, remainder = divmod(number, 1000)

    result = f"{_under_1000(thousands)} thousand"

    if remainder > 0:
        result += f" {_under_1000(remainder)}"

    return result