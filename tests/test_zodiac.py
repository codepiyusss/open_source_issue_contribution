
import pytest

from fixit.cli import main
from fixit.zodiac import zodiac_sign


@pytest.mark.parametrize(
    ("birth_date", "expected"),
    [
        ("2000-05-17", "Taurus"),
        ("2000-03-20", "Pisces"),
        ("2000-03-21", "Aries"),
        ("2000-07-25", "Leo"),
        ("2000-12-25", "Capricorn"),
        ("2001-01-10", "Capricorn"),
        ("2001-02-19", "Pisces"),
    ],
)
def test_zodiac_sign(birth_date, expected):
    assert zodiac_sign(birth_date) == expected


@pytest.mark.parametrize(
    "birth_date",
    [
        "2000-02-30",
        "25-12-2000",
        "invalid-date",
        "",
    ],
)
def test_zodiac_sign_invalid_date(birth_date):
    with pytest.raises(ValueError):
        zodiac_sign(birth_date)


def test_zodiac_cli(capsys):
    assert main(["zodiac", "2000-05-17"]) == 0
    assert capsys.readouterr().out == "Taurus\n"
