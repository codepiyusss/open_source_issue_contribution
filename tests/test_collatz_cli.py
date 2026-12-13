"""Tests for the collatz CLI command."""

import subprocess
import sys


def test_collatz_command_runs():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "collatz", "7"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "7 -> 22 -> 11 -> 34 -> 17 -> 52 -> 26 -> 13 -> 40 -> 20 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1" in result.stdout


def test_collatz_rejects_zero():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "collatz", "0"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "at least 1" in result.stderr


def test_collatz_rejects_negative():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "collatz", "-5"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "at least 1" in result.stderr