import pytest

from fixit.cli import main
from fixit.config import load_config


def test_missing_config_returns_empty_defaults(tmp_path):
    assert load_config(tmp_path / ".fixit.json") == {}


def test_load_config_reads_password_length(tmp_path):
    path = tmp_path / ".fixit.json"
    path.write_text('{"password": {"length": 16}}', encoding="utf-8")

    assert load_config(path) == {"password": {"length": 16}}


@pytest.mark.parametrize("contents", ["{}", '{"password": {}}'])
def test_password_length_is_optional(tmp_path, contents):
    path = tmp_path / ".fixit.json"
    path.write_text(contents, encoding="utf-8")

    assert load_config(path).get("password", {}).get("length") is None


@pytest.mark.parametrize("value", ["null", "[]", "16"])
def test_password_section_must_be_an_object(tmp_path, value):
    path = tmp_path / ".fixit.json"
    path.write_text(f'{{"password": {value}}}', encoding="utf-8")

    with pytest.raises(TypeError, match="JSON object for 'password'"):
        load_config(path)


@pytest.mark.parametrize("value", ['"16"', "16.0", "true", "false", "null"])
def test_password_length_must_be_an_integer(tmp_path, value):
    path = tmp_path / ".fixit.json"
    path.write_text(f'{{"password": {{"length": {value}}}}}', encoding="utf-8")

    with pytest.raises(TypeError, match=r"password\.length.*integer"):
        load_config(path)


@pytest.mark.parametrize("length", [0, -1])
def test_password_length_must_be_positive(tmp_path, length):
    path = tmp_path / ".fixit.json"
    path.write_text(f'{{"password": {{"length": {length}}}}}', encoding="utf-8")

    with pytest.raises(ValueError, match=r"password\.length.*positive"):
        load_config(path)


def test_default_config_path_uses_home_directory(tmp_path, monkeypatch):
    monkeypatch.setattr("pathlib.Path.home", lambda: tmp_path)
    path = tmp_path / ".fixit.json"
    path.write_text('{"password": {"length": 8}}', encoding="utf-8")

    assert load_config() == {"password": {"length": 8}}


def test_invalid_json_reports_location(tmp_path):
    path = tmp_path / ".fixit.json"
    path.write_text("{\n  invalid}", encoding="utf-8")

    with pytest.raises(ValueError, match="line 2, column 3"):
        load_config(path)


def test_non_object_config_is_rejected(tmp_path):
    path = tmp_path / ".fixit.json"
    path.write_text("[]", encoding="utf-8")

    with pytest.raises(TypeError, match="JSON object"):
        load_config(path)


def test_invalid_utf8_is_rejected(tmp_path):
    path = tmp_path / ".fixit.json"
    path.write_bytes(b"\xff")

    with pytest.raises(ValueError, match="UTF-8"):
        load_config(path)


def test_directory_is_reported_as_unreadable(tmp_path):
    with pytest.raises(ValueError, match="Cannot read config file"):
        load_config(tmp_path)


@pytest.mark.parametrize("contents", [None, "{}", '{"password": {}}'])
def test_cli_uses_builtin_length_without_configured_length(tmp_path, capsys, contents):
    path = tmp_path / ".fixit.json"
    if contents is not None:
        path.write_text(contents, encoding="utf-8")

    assert main(["password"], config_path=path) == 0
    assert len(capsys.readouterr().out.rstrip("\n")) == 12


@pytest.mark.parametrize(
    ("options", "expected_length"),
    [([], 16), (["--length", "8"], 8), (["--length", "12"], 12)],
)
def test_cli_password_length_precedence(tmp_path, capsys, options, expected_length):
    path = tmp_path / "custom.json"
    path.write_text('{"password": {"length": 16}}', encoding="utf-8")

    assert main(["password", *options], config_path=path) == 0
    assert len(capsys.readouterr().out.rstrip("\n")) == expected_length


def test_cli_explicit_zero_is_not_replaced_by_config(tmp_path, capsys):
    path = tmp_path / ".fixit.json"
    path.write_text('{"password": {"length": 16}}', encoding="utf-8")

    assert main(["password", "--length", "0"], config_path=path) == 1
    assert "too short" in capsys.readouterr().err


def test_cli_configured_length_respects_character_requirements(tmp_path, capsys):
    path = tmp_path / ".fixit.json"
    path.write_text('{"password": {"length": 2}}', encoding="utf-8")

    assert main(["password", "--exclude-ambiguous"], config_path=path) == 0
    password = capsys.readouterr().out.rstrip("\n")
    assert len(password) == 2
    assert set(password).isdisjoint("0Oo1lI")

    assert main(["password", "--symbols"], config_path=path) == 1
    assert "too short" in capsys.readouterr().err


def test_cli_password_setting_does_not_affect_other_commands(tmp_path, capsys):
    path = tmp_path / ".fixit.json"
    path.write_text('{"password": {"length": 16}}', encoding="utf-8")

    assert main(["palindrome", "level"], config_path=path) == 0
    assert capsys.readouterr().out.strip() == "True"


@pytest.mark.parametrize("contents", ["{", '{"password": {"length": 0}}'])
def test_cli_skips_invalid_config_when_no_default_is_needed(tmp_path, capsys, contents):
    path = tmp_path / ".fixit.json"
    path.write_text(contents, encoding="utf-8")

    assert main(["palindrome", "level"], config_path=path) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "True"
    assert captured.err == ""

    assert main(["password", "--length", "8"], config_path=path) == 0
    captured = capsys.readouterr()
    assert len(captured.out.rstrip("\n")) == 8
    assert captured.err == ""


@pytest.mark.parametrize(
    "argv", [["palindrome", "level"], ["password", "--length", "8"]]
)
def test_cli_does_not_call_loader_when_no_default_is_needed(monkeypatch, argv):
    def unexpected_load(*args):
        pytest.fail("This command should not read the configuration file")

    monkeypatch.setattr("fixit.cli.load_config", unexpected_load)
    assert main(argv) == 0


@pytest.mark.parametrize(
    ("contents", "message"),
    [("{", "Invalid JSON"), ('{"password": {"length": true}}', "password.length")],
)
def test_cli_reports_invalid_config_without_traceback(
    tmp_path, capsys, contents, message
):
    path = tmp_path / ".fixit.json"
    path.write_text(contents, encoding="utf-8")

    assert main(["password"], config_path=path) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert message in captured.err
    assert "Traceback" not in captured.err
