"""Tests for the charfreq CLI command."""

import subprocess
import sys


def test_charfreq_basic():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "charfreq", "hello"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "h: 1" in result.stdout
    assert "e: 1" in result.stdout
    assert "l: 2" in result.stdout
    assert "o: 1" in result.stdout


def test_charfreq_ignore_case():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "charfreq", "Hello", "--ignore-case"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "h: 1" in result.stdout
    assert "e: 1" in result.stdout
    assert "l: 2" in result.stdout
    assert "o: 1" in result.stdout


def test_charfreq_spaces():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "charfreq", "a b"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "' ': 1" in result.stdout