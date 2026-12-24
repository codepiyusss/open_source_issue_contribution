"""Duration formatting helpers."""


def format_duration(seconds: int) -> str:
    """Format a number of seconds as hours, minutes and seconds.

    Parts that are zero are skipped, and 0 seconds gives ``"0s"``.

    Example:
        format_duration(3725) returns "1h 2m 5s".

    Raises:
        ValueError: If ``seconds`` is not an integer, or is negative.
    """
    if isinstance(seconds, bool) or not isinstance(seconds, int):
        raise ValueError(f"Error: seconds must be an integer, got {seconds!r}")
    if seconds < 0:
        raise ValueError("Error: seconds must not be negative")

    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    parts = []
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    if secs:
        parts.append(f"{secs}s")
    return " ".join(parts) if parts else "0s"
