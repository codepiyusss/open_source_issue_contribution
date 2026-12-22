"""Multiplication table helpers."""


def times_table(number: int, up_to: int = 10) -> list[str]:
    """Return the multiplication table for ``number`` as a list of lines.

    Each line has the form ``"<number> x <i> = <product>"`` for ``i``
    from 1 to ``up_to``.

    Example:
        times_table(7, 3) returns ["7 x 1 = 7", "7 x 2 = 14", "7 x 3 = 21"].

    Raises:
        ValueError: If either argument is not an integer, or ``up_to``
            is outside the range 1 to 100.
    """
    for name, value in (("number", number), ("up_to", up_to)):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"Error: {name} must be an integer, got {value!r}")
    if not 1 <= up_to <= 100:
        raise ValueError("Error: up_to must be between 1 and 100")

    return [f"{number} x {i} = {number * i}" for i in range(1, up_to + 1)]
