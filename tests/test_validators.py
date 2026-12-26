import pytest

from fixit import cli, validators


@pytest.mark.parametrize(
    "number",
    [
        "9876543210",
        "6876543210",
        "7876543210",
        "8876543210",
        "9123456789",
        "+919876543210",
        "+91 98765 43210",
        "919876543210",
        "91-98765-43210",
        "09876543210",
        "0 98765 43210",
        "98765-43210",
        " 9876543210 ",
    ],
)
def test_validate_mobile_valid(number):
    assert validators.validate_mobile(number) is True


@pytest.mark.parametrize(
    "number",
    [
        "",
        "   ",
        "---",
        "1234567890",
        "5876543210",
        "987654321",
        "98765432100",
        "98765abc10",
        "+1 9876543210",
        "+91 09876543210",
        "009876543210",
        "+91+919876543210",
        "98765@43210",
        "98765.43210",
        "91",
        "+91",
        "0000000000",
        "९८७६५४३२१०",
        "٩٨٧٦٥٤٣٢١٠",
    ],
)
def test_validate_mobile_invalid(number):
    with pytest.raises(ValueError):
        validators.validate_mobile(number)


def test_mobile_command_valid(capsys):
    assert cli.main(["mobile", "9876543210"]) == 0
    assert capsys.readouterr().out == "valid\n"


def test_mobile_command_invalid(capsys):
    assert cli.main(["mobile", "1234567890"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "invalid Indian mobile number" in captured.err


@pytest.mark.parametrize(
    "email",
    [
        "name@example.com",
        "user@gmail.com",
        "hello.world@university.edu",
    ],
)
def test_validate_email_valid(email):
    assert validators.validate_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "@example.com",
        "nameexample.com",
        "name@@example.com",
        "name @example.com",
        "name@example..com",
    ],
)
def test_validate_email_invalid(email):
    with pytest.raises(ValueError):
        validators.validate_email(email)

def test_email_check_command_valid(capsys):
    assert cli.main(["email-check", "name@example.com"]) == 0
    assert capsys.readouterr().out == "valid\n"


def test_email_check_command_invalid(capsys):
    assert cli.main(["email-check", "@example.com"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "email" in captured.err

@pytest.mark.parametrize(
    "number",
    [
        "9780306406157",
        "978-0-306-40615-7",
        "978 0 306 40615 7",
        "9780306406140",
    ],
)
def test_validate_isbn_valid(number):
    assert validators.validate_isbn(number) is True

@pytest.mark.parametrize(
    "number",
    [
        "",
        "0306406152",
        "978030640615",
        "97803064061577",
        "978030640615X",
        "9780306406158",
        "९७८०३०६४०६१५७",
    ],
)
def test_validate_isbn_invalid(number):
    with pytest.raises(ValueError):
        validators.validate_isbn(number)

def test_isbn_command_valid(capsys):
    assert cli.main(["isbn", "978-0-306-40615-7"]) == 0
    assert capsys.readouterr().out == "valid\n"

def test_isbn_command_invalid(capsys):
    assert cli.main(["isbn", "9780306406158"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "invalid ISBN-13 checksum" in captured.err