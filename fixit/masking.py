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