def mask_email(email: str) -> str:
    """Mask an email address, keeping its first character and domain."""

    if not isinstance(email, str) or email.count("@") != 1:
        raise ValueError("Invalid email address")

    username, domain = email.split("@")

    if not username or not domain or "." not in domain:
        raise ValueError("Invalid email address")

    if len(username) == 1:
        return f"*@{domain}"

    return f"{username[0]}***@{domain}"


def mask_number(number: str) -> str:
    """Mask all but the last four digits of a number."""
    if not isinstance(number, str):
        raise ValueError("number must contain at least 5 digits")

    cleaned = number.replace(" ", "").replace("-", "")
    if len(cleaned) < 5 or not cleaned.isdigit():
        raise ValueError("number must contain at least 5 digits")

    return "*" * (len(cleaned) - 4) + cleaned[-4:]
