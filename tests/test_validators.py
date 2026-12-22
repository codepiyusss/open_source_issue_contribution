import pytest

from fixit.cli import main
from fixit.validators import validate_pan


def test_validate_pan_normal_input():
    assert validate_pan("ABCDE1234F") == "valid format"


def test_validate_pan_accepts_lower_case():
    assert validate_pan("abcde1234f") == "valid format"


@pytest.mark.parametrize(
    "value",
    [
        "ABCDE123F",
        "ABCDE12345F",
        "ABCD1234F",
        "ABCDE12345",
        "ABC1E1234F",
        "ABCDE12A4F",
        "",
        1234567890,
        None,
    ],
)
def test_validate_pan_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        validate_pan(value)


def test_cli_pan_normal_input(capsys):
    result = main(["pan", "ABCDE1234F"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "valid format"


def test_cli_pan_invalid_input_fails(capsys):
    result = main(["pan", "not-a-pan"])

    assert result == 1
    assert "five letters" in capsys.readouterr().err
