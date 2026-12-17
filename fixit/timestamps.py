"""Unix timestamp helpers."""

from datetime import datetime, timezone


def format_timestamp(timestamp: int) -> str:
    """Return a Unix timestamp as a readable UTC date and time.

    Args:
        timestamp: Seconds since the Unix epoch (1970-01-01 00:00:00 UTC).

    Returns:
        The timestamp formatted as ``YYYY-MM-DD HH:MM:SS UTC``.

    Raises:
        ValueError: If ``timestamp`` is not an integer or is out of range.
    """
    if isinstance(timestamp, bool) or not isinstance(timestamp, int):
        raise ValueError("timestamp must be an integer")

    try:
        moment = datetime.fromtimestamp(timestamp, tz=timezone.utc)
    except (OverflowError, OSError, ValueError, TypeError) as exc:
        raise ValueError("timestamp out of range") from exc

    return moment.strftime("%Y-%m-%d %H:%M:%S UTC")
