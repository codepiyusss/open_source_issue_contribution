"""Tests for the calendar CLI command."""

import subprocess
import sys


def test_calendar_basic():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "calendar", "12", "2024"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "December 2024" in result.stdout


def test_calendar_january():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "calendar", "1", "2025"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "January 2025" in result.stdout


def test_calendar_rejects_invalid_month():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "calendar", "13", "2024"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0