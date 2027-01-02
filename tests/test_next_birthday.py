"""Tests for next_birthday and the `fixit next-birthday` CLI command."""

from datetime import date

import pytest

from fixit.cli import main
from fixit.dates import next_birthday


def test_next_birthday_upcoming_this_year():
    assert next_birthday("2000-05-17", today=date(2026, 5, 10)) == 7


def test_next_birthday_today_is_zero():
    assert next_birthday("2000-05-17", today=date(2026, 5, 17)) == 0


def test_next_birthday_already_passed_this_year():
    # 2026 is not a leap year, so 2026-05-18 -> 2027-05-17 is 364 days.
    assert next_birthday("2000-05-17", today=date(2026, 5, 18)) == 364


def test_next_birthday_leap_day_in_leap_year():
    assert next_birthday("2004-02-29", today=date(2024, 2, 28)) == 1
    assert next_birthday("2004-02-29", today=date(2024, 2, 29)) == 0


def test_next_birthday_leap_day_in_non_leap_year_waits_for_next_leap_year():
    # From 2027-01-02 to 2028-02-29 is 423 days.
    assert next_birthday("2004-02-29", today=date(2027, 1, 2)) == 423
    # Day after a leap-day birthday waits until the next leap year (2028-02-29).
    assert next_birthday("2004-02-29", today=date(2024, 3, 1)) == 1460


@pytest.mark.parametrize("birth", ["2000-2-01", "20000201", "2000-02-30", "not-a-date", ""])
def test_next_birthday_rejects_invalid_birth_dates(birth):
    with pytest.raises(ValueError):
        next_birthday(birth, today=date(2026, 1, 1))


def test_next_birthday_rejects_future_birth_date():
    with pytest.raises(ValueError, match="future"):
        next_birthday("2026-01-02", today=date(2026, 1, 1))


def test_next_birthday_rejects_invalid_today():
    with pytest.raises(ValueError, match="date"):
        next_birthday("2000-05-17", today="2026-01-01")  # type: ignore[arg-type]


def test_next_birthday_cli_prints_days(capsys, monkeypatch):
    # Freeze date.today() so the CLI test does not depend on the system clock.
    fixed_date = type(
        "FixedDate",
        (date,),
        {"today": classmethod(lambda cls: cls(2026, 5, 10))},
    )
    monkeypatch.setattr("fixit.dates.date", fixed_date)

    assert main(["next-birthday", "2000-05-17"]) == 0
    assert capsys.readouterr().out.strip() == "7"


def test_next_birthday_cli_invalid_input(capsys):
    assert main(["next-birthday", "not-a-date"]) == 1
    assert capsys.readouterr().err.strip() != ""
