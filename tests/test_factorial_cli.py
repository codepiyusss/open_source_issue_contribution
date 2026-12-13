"""Tests for the factorial CLI command."""

import subprocess
import sys


def test_factorial_known_values():
    cases = [
        ("0", "1"),
        ("1", "1"),
        ("5", "120"),
        ("10", "3628800"),
    ]
    for num, expected in cases:
        result = subprocess.run(
            [sys.executable, "-m", "fixit", "factorial", num],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, f"Failed for {num}: {result.stderr}"
        assert expected in result.stdout, f"Failed for {num}: got {result.stdout}"


def test_factorial_rejects_negative():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "factorial", "-1"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "non-negative" in result.stderr