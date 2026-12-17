import platform
import shutil
from pathlib import Path

import fixit
from fixit import doctor
from fixit.cli import main


def test_check_installation_reports_command_on_path(monkeypatch):
    monkeypatch.setattr(shutil, "which", lambda name: "/usr/local/bin/fixit")

    info = doctor.check_installation()

    assert info["python_version"] == platform.python_version()
    assert info["command_path"] == "/usr/local/bin/fixit"
    assert info["on_path"] is True
    assert info["hint"] is None
    assert Path(info["package_path"]) == Path(fixit.__file__).resolve().parent


def test_check_installation_suggests_module_when_command_missing(monkeypatch):
    monkeypatch.setattr(shutil, "which", lambda name: None)

    info = doctor.check_installation()

    assert info["command_path"] is None
    assert info["on_path"] is False
    assert "python -m fixit" in info["hint"]


def test_check_installation_accepts_custom_which():
    calls = []

    def fake_which(name):
        calls.append(name)
        return "/opt/fixit"

    info = doctor.check_installation(which=fake_which)

    assert calls == ["fixit"]
    assert info["command_path"] == "/opt/fixit"


def test_format_installation_prints_command_path():
    lines = doctor.format_installation(
        {
            "python_version": "3.12.0",
            "package_path": "/tmp/fixit",
            "command_path": "/usr/local/bin/fixit",
            "on_path": True,
            "hint": None,
        }
    )

    assert lines == [
        "Python 3.12.0",
        "fixit package: /tmp/fixit",
        "fixit command: /usr/local/bin/fixit",
    ]


def test_format_installation_prints_hint_when_command_missing():
    lines = doctor.format_installation(
        {
            "python_version": "3.12.0",
            "package_path": "/tmp/fixit",
            "command_path": None,
            "on_path": False,
            "hint": "python -m fixit",
        }
    )

    assert "fixit command: not found on PATH" in lines
    assert "try: python -m fixit" in lines


def test_doctor_cli_prints_command_path(capsys, monkeypatch):
    monkeypatch.setattr(doctor.shutil, "which", lambda name: "/usr/local/bin/fixit")

    result = main(["doctor"])
    output = capsys.readouterr().out

    assert result == 0
    assert f"Python {platform.python_version()}" in output
    assert "fixit package:" in output
    assert "fixit command: /usr/local/bin/fixit" in output
    assert "python -m fixit" not in output


def test_doctor_cli_suggests_module_when_command_missing(capsys, monkeypatch):
    monkeypatch.setattr(doctor.shutil, "which", lambda name: None)

    result = main(["doctor"])
    output = capsys.readouterr().out

    assert result == 0
    assert f"Python {platform.python_version()}" in output
    assert "fixit command: not found on PATH" in output
    assert "python -m fixit" in output
