"""Semantic version (MAJOR.MINOR.PATCH) parsing and comparison."""

import re

_SEMVER_RE = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")


def parse_version(version: str) -> tuple[int, int, int]:
    """Parse a strict MAJOR.MINOR.PATCH version string into integer parts."""
    try:
        match = _SEMVER_RE.fullmatch(version)
    except TypeError as exc:
        raise ValueError(f"invalid version: {version!r}") from exc

    if match is None:
        raise ValueError(
            f"invalid version {version!r}: expected MAJOR.MINOR.PATCH with non-negative integers"
        )

    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def compare_versions(first: str, second: str) -> str:
    """Compare two MAJOR.MINOR.PATCH version strings numerically.

    Returns a formatted comparison such as ``'1.2.0 < 1.10.0'``.
    """
    left = parse_version(first)
    right = parse_version(second)

    if left < right:
        operator = "<"
    elif left > right:
        operator = ">"
    else:
        operator = "="

    return f"{first} {operator} {second}"
