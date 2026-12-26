"""Validation helpers for fixit commands."""


def validate_mobile(number: str) -> bool:
    """Validate an Indian mobile number.

    Args:
        number: Mobile number, optionally prefixed with +91, 91 or 0.

    Returns:
        True when the number is a valid Indian mobile number.

    Raises:
        ValueError: If the number is not a valid Indian mobile number.
    """
    cleaned = number.replace(" ", "").replace("-", "")
    has_country_code = cleaned.startswith("+")
    digits = cleaned[1:] if has_country_code else cleaned

    if not digits or not all("0" <= char <= "9" for char in digits):
        raise ValueError(
            "mobile number must contain only digits, spaces, hyphens "
            "and an optional leading '+'"
        )

    if has_country_code:
        if len(digits) != 12 or not digits.startswith("91"):
            raise ValueError("unsupported country code; expected +91")
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    elif len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]

    if len(digits) != 10 or digits[0] not in "6789":
        raise ValueError("invalid Indian mobile number")

    return True


def validate_email(email: str) -> bool:
    """Perform a simple email check, not a full standard check.

    Args:
        email: The email address to validate.

    Returns:
        True when the email has the required basic structure.

    Raises:
        ValueError: If the email does not meet the basic requirements.
    """
    if email.count("@") != 1:
        raise ValueError("email must contain exactly one @")

    local, domain = email.split("@")

    if not local:
        raise ValueError("email must have a non-empty part before @")

    if "." not in domain:
        raise ValueError("email domain must contain at least one dot")

    if " " in email:
        raise ValueError("email must not contain spaces")

    if ".." in email:
        raise ValueError("email must not contain consecutive dots")

    return True

