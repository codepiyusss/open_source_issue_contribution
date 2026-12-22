"""Format-check helpers for identification numbers.

These checks only look at the shape of a value. They cannot tell
whether the number was really issued to anyone.
"""

import re

_PAN_PATTERN = re.compile(r"[A-Z]{5}[0-9]{4}[A-Z]")


def validate_pan(value: str) -> str:
    """Check the format of an Indian PAN number.

    The format is five letters, four digits and one letter, for
    example ``ABCDE1234F``. Lower case is accepted and converted to
    upper case. This only checks the format; it cannot tell whether
    the PAN exists.

    Returns:
        ``"valid format"`` when the shape is right.

    Raises:
        ValueError: If the value is not a string in PAN format.
    """
    if not isinstance(value, str):
        raise ValueError(f"Error: PAN must be a string, got {value!r}")
    if _PAN_PATTERN.fullmatch(value.strip().upper()) is None:
        raise ValueError(
            "Error: PAN must be five letters, four digits and one "
            "letter (for example ABCDE1234F)"
        )
    return "valid format"
