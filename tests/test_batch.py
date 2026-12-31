
from unittest.mock import patch
from fixit import batch


def test_batch_execution(tmp_path, monkeypatch):
    file = tmp_path / "commands.txt"
    file.write_text("password\n wc 'hi its me'\n")

    monkeypatch.setattr(batch, "__file__", str(tmp_path / "test.py"))

    with patch("fixit.cli.main") as mock_main:
        batch.batch_execution("commands.txt")

    assert mock_main.call_count == 2
