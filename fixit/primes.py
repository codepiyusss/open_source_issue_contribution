"""Prime number checking utilities."""


def is_prime(number: int) -> bool:
    """Return True if number is prime, otherwise False.

    Args:
        number: Integer to check.

    Returns:
        True if the number is prime, False otherwise.
    """
    if number < 2:
        return False

    if number in (2, 3):
        return True

    if number % 2 == 0 or number % 3 == 0:
        return False

    divisor = 5

    while divisor * divisor <= number:
        if number % divisor == 0:
            return False

        second_divisor = divisor + 2

        if second_divisor * second_divisor <= number:
            if number % second_divisor == 0:
                return False

        divisor += 6

    return True
