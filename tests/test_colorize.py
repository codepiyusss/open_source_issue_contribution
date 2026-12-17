"""Tests for colorizing True and False results."""

import sys

import pytest

from fixit.cli import main
from fixit.colorize import colorize_bool

GREEN = "\033[32m"
RED = "\033[31m"
RESET = "\033[0m"


class FakeStream:
    """Minimal stream stub with a configurable isatty() result."""

    def __init__(self, isatty):
        self._isatty = isatty
        self.written = []

    def isatty(self):
        return self._isatty

    def write(self, text):
        self.written.append(text)

    def flush(self):
        pass

    @property
    def output(self):
        return "".join(self.written)


@pytest.fixture(autouse=True)
def clear_no_color(monkeypatch):
    monkeypatch.delenv("NO_COLOR", raising=False)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (True, "\033[32mTrue\033[0m"),
        (False, "\033[31mFalse\033[0m"),
    ],
)
def test_colorize_bool_uses_exact_ansi_codes(value, expected):
    assert colorize_bool(value, stream=FakeStream(isatty=True)) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [(True, "True"), (False, "False")],
)
def test_colorize_bool_is_plain_when_not_a_tty(value, expected):
    assert colorize_bool(value, stream=FakeStream(isatty=False)) == expected


@pytest.mark.parametrize("value", [True, False])
@pytest.mark.parametrize("isatty", [True, False])
@pytest.mark.parametrize("no_color", [None, "1"])
def test_colorize_bool_matrix(value, isatty, no_color, monkeypatch):
    if no_color is not None:
        monkeypatch.setenv("NO_COLOR", no_color)

    result = colorize_bool(value, stream=FakeStream(isatty=isatty))
    text = "True" if value else "False"

    if isatty and no_color is None:
        color = GREEN if value else RED
        assert result == f"{color}{text}{RESET}"
    else:
        assert result == text


def test_colorize_bool_empty_no_color_still_disables_color(monkeypatch):
    monkeypatch.setenv("NO_COLOR", "")

    assert colorize_bool(True, stream=FakeStream(isatty=True)) == "True"


def test_colorize_bool_defaults_to_sys_stdout(monkeypatch):
    monkeypatch.setattr(sys, "stdout", FakeStream(isatty=True))

    assert colorize_bool(False) == "\033[31mFalse\033[0m"


def test_colorize_bool_stream_without_isatty_is_plain():
    assert colorize_bool(True, stream=object()) == "True"


@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        (["palindrome", "level"], "True\n"),
        (["palindrome", "hello"], "False\n"),
        (["anagram", "listen", "silent"], "True\n"),
        (["anagram", "a", "b"], "False\n"),
        (["leap-year", "2024"], "True\n"),
        (["leap-year", "2023"], "False\n"),
        (["armstrong", "153"], "True\n"),
        (["armstrong", "100"], "False\n"),
    ],
)
def test_cli_prints_plain_bool_without_a_tty(capsys, argv, expected):
    assert main(argv) == 0

    captured = capsys.readouterr()
    assert captured.out == expected
    assert "\033[" not in captured.out


@pytest.mark.parametrize(
    ("argv", "expected"),
    [
        (["palindrome", "level"], "\033[32mTrue\033[0m\n"),
        (["anagram", "a", "b"], "\033[31mFalse\033[0m\n"),
        (["leap-year", "2023"], "\033[31mFalse\033[0m\n"),
        (["armstrong", "153"], "\033[32mTrue\033[0m\n"),
    ],
)
def test_cli_colors_bool_when_stdout_is_a_tty(monkeypatch, argv, expected):
    stream = FakeStream(isatty=True)
    monkeypatch.setattr(sys, "stdout", stream)

    assert main(argv) == 0
    assert stream.output == expected
