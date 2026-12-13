"""Tests for the armstrong CLI command."""

import subprocess
import sys


def test_armstrong_known_numbers():
    for num in ["153", "370", "371", "407"]:
        result = subprocess.run(
            [sys.executable, "-m", "fixit", "armstrong", num],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert f"{num} is an Armstrong number" in result.stdout


def test_armstrong_non_armstrong():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "armstrong", "123"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "123 is not an Armstrong number" in result.stdout


def test_armstrong_rejects_negative():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "armstrong", "-1"],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "non-negative" in result.stderr