"""Data size formatting helpers."""

from decimal import Decimal, localcontext

UNITS = ("B", "KB", "MB", "GB", "TB")


def format_size(num_bytes: int) -> str:
    """Return a byte count as a human-friendly size using 1024-based units.

    Values below 1024 are returned as whole bytes, such as ``"512 B"``.
    Larger values are shown with two decimals in the largest unit that fits.
    Units stop at TB, so values of 1024**5 bytes or more are shown in TB,
    such as ``"1024.00 TB"``.

    Args:
        num_bytes: Number of bytes as a non-negative integer.

    Returns:
        The formatted size with a unit from B, KB, MB, GB or TB.

    Raises:
        ValueError: If ``num_bytes`` is not a non-negative integer.
    """
    if (
        not isinstance(num_bytes, int)
        or isinstance(num_bytes, bool)
        or num_bytes < 0
    ):
        raise ValueError(
            f"Error: size must be a non-negative integer, got {num_bytes!r}"
        )

    if num_bytes < 1024:
        return f"{num_bytes} B"

    unit_index = 0
    while unit_index < len(UNITS) - 1 and num_bytes >= 1024 ** (unit_index + 1):
        unit_index += 1

    divisor = 1024**unit_index
    try:
        value = num_bytes / divisor
    except OverflowError:
        with localcontext() as ctx:
            ctx.prec = len(str(num_bytes)) + 5
            value = Decimal(num_bytes) / Decimal(divisor)
    return f"{value:.2f} {UNITS[unit_index]}"
