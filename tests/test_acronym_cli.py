"""Tests for the acronym CLI command."""

import subprocess
import sys


def test_acronym_command_runs():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "acronym", "Don't Repeat Yourself"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "DRY" in result.stdout


def test_acronym_command_multiple_words():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "acronym", "Open Source Software"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "OSS" in result.stdout


def test_acronym_command_single_word():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "acronym", "Hello"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "H" in result.stdout