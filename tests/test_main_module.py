import subprocess
import sys


def test_module_entry_point_palindrome():
    result = subprocess.run(
        [sys.executable, "-m", "fixit", "palindrome", "level"],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert result.stdout.strip() == "True"


def test_module_entry_point_reads_home_config(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    path = tmp_path / ".fixit.json"
    path.write_text('{"password": {"length": 16}}', encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-m", "fixit", "password"],
        check=False,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert len(result.stdout.rstrip("\n")) == 16
