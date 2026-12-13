"""Tests for the about CLI command."""

import subprocess
import sys


def test_about_command_runs():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "about"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "fixit version" in result.stdout
    assert "A tiny command-line toolbox" in result.stdout


def test_about_command_prints_version():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "about"],
        capture_output=True,
        text=True,
    )
    assert "version 0.1.0" in result.stdout