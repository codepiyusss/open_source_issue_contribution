import pytest

from fixit.cli import main
from fixit.masking import mask_email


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