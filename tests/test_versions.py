import pytest

from fixit.cli import main
from fixit.versions import compare_versions, parse_version


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [
        ("1.2.0", "1.10.0", "1.2.0 < 1.10.0"),
        ("2.0.0", "1.9.9", "2.0.0 > 1.9.9"),
        ("1.2.3", "1.2.3", "1.2.3 = 1.2.3"),
        ("0.0.0", "0.0.1", "0.0.0 < 0.0.1"),
        ("0.10.2", "0.2.99", "0.10.2 > 0.2.99"),
        ("10.0.0", "2.0.0", "10.0.0 > 2.0.0"),
    ],
)
def test_compare_versions_valid(first, second, expected):
    assert compare_versions(first, second) == expected


@pytest.mark.parametrize(
    "bad_version",
    [
        "",
        "1",
        "1.2",
        "1.2.3.4",
        "v1.2.3",
        "1.2.3-alpha",
        "01.2.3",
        "1.-2.3",
        "1.2.a",
        " 1.2.3 ",
    ],
)
def test_parse_version_invalid(bad_version):
    with pytest.raises(ValueError):
        parse_version(bad_version)


def test_compare_versions_invalid_raises():
    with pytest.raises(ValueError):
        compare_versions("1.2", "1.2.0")
    with pytest.raises(ValueError):
        compare_versions("1.2.0", "v1.2.0")


def test_cli_semver_compare_valid(capsys):
    code = main(["semver-compare", "1.2.0", "1.10.0"])
    captured = capsys.readouterr()

    assert code == 0
    assert captured.out == "1.2.0 < 1.10.0\n"
    assert captured.err == ""


def test_cli_semver_compare_invalid(capsys):
    code = main(["semver-compare", "1.2", "1.10.0"])
    captured = capsys.readouterr()

    assert code == 1
    assert captured.out == ""
    assert "invalid version" in captured.err
