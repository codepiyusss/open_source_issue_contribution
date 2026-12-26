"""Multiplication table generator."""


def multiplication_table(number: int, up_to: int = 10) -> list[str]:
    """Generate a multiplication table."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise ValueError("number must be an integer")

    if isinstance(up_to, bool) or not isinstance(up_to, int):
        raise ValueError("up_to must be an integer")

    if not 1 <= up_to <= 100:
        raise ValueError("up_to must be between 1 and 100")

    result = []

    for i in range(1, up_to + 1):
        line = f"{number} x {i} = {number * i}"
        result.append(line)

    return result
