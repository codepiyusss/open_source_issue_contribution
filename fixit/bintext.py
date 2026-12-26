"""Utilities for converting text to and from binary."""


def encode(text: str) -> str:
    """Convert text into space-separated 8-bit UTF-8 binary."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    return " ".join(f"{byte:08b}" for byte in text.encode("utf-8"))


def decode(binary_text: str) -> str:
    """Convert space-separated 8-bit UTF-8 binary into text."""
    if not isinstance(binary_text, str):
        raise TypeError("binary input must be a string")

    if not binary_text:
        return ""

    groups = binary_text.split()

    if any(
        len(group) != 8 or any(bit not in "01" for bit in group)
        for group in groups
    ):
        raise ValueError("binary input must contain 8-bit groups")

    try:
        return bytes(int(group, 2) for group in groups).decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("binary input is not valid UTF-8") from exc
