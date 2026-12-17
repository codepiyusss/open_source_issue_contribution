"""Tests for the single-source version lookup (issue #251)."""

import importlib.metadata
import re
import subprocess
import sys
from pathlib import Path

import pytest

import fixit
from fixit import _read_version
from fixit.cli import main

PYPROJECT = Path(__file__).resolve().parent.parent / "pyproject.toml"


def test_version_matches_installed_metadata():
    assert fixit.__version__ == importlib.metadata.version("fixit")


def test_pyproject_is_the_single_source_of_the_version():
    pyproject = PYPROJECT.read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"$', pyproject, re.MULTILINE)

    assert match is not None
    assert match.group(1) == fixit.__version__


def test_read_version_falls_back_when_package_is_not_installed(monkeypatch):
    def raise_not_found(name):
        raise importlib.metadata.PackageNotFoundError(name)

    monkeypatch.setattr(importlib.metadata, "version", raise_not_found)

    assert _read_version() == "0.0.0"


def test_version_flag_prints_fixit_and_version(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])

    assert exc_info.value.code == 0
    assert capsys.readouterr().out.strip() == f"fixit {fixit.__version__}"


def test_module_version_flag_prints_fixit_and_version():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "--version"],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert result.stdout.strip() == f"fixit {fixit.__version__}"
