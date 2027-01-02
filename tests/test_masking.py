import pytest

from fixit.cli import main
from fixit.masking import mask_email, mask_number


def test_mask_email_normal():
    assert mask_email("name@example.com") == "n***@example.com"


def test_mask_email_single_character():
    assert mask_email("a@gmail.com") == "*@gmail.com"


@pytest.mark.parametrize(
    "email",
    ["invalid-email", "", "@example.com", "name@", "a@b@c.com", "name@domain"],
)
def test_mask_email_invalid(email):
    with pytest.raises(ValueError):
        mask_email(email)


def test_mask_email_cli(capsys):
    assert main(["mask-email", "name@example.com"]) == 0
    assert capsys.readouterr().out == "n***@example.com\n"


def test_mask_email_cli_invalid(capsys):
    assert main(["mask-email", "invalid-email"]) == 1
    assert "Invalid email address" in capsys.readouterr().err


def test_mask_number_normal():
    assert mask_number("1234567890123456") == "************3456"


def test_mask_number_ignores_spaces_and_hyphens():
    assert mask_number("1234-5678 9012") == "********9012"


def test_mask_number_minimum_length():
    assert mask_number("12345") == "*2345"


@pytest.mark.parametrize("number", ["1234", "1234a678", ""])
def test_mask_number_invalid(number):
    with pytest.raises(ValueError):
        mask_number(number)


def test_mask_number_cli(capsys):
    assert main(["mask-number", "1234567890123456"]) == 0
    assert capsys.readouterr().out == "************3456\n"


def test_mask_number_cli_invalid(capsys):
    assert main(["mask-number", "1234"]) == 1
    assert "at least 5 digits" in capsys.readouterr().err
