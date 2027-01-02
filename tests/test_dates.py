from datetime import date

import pytest

from fixit.cli import main
from fixit.dates import add_days, days_until, week_number, weekday_name
from fixit.dates import add_days, days_until, weekday_name
from fixit.dates import working_days


def test_days_until_future_date():
    assert days_until("2026-12-25", today=date(2026, 12, 20)) == 5


def test_days_until_same_day():
    assert days_until("2026-12-25", today=date(2026, 12, 25)) == 0


def test_days_until_past_date():
    assert days_until("2026-12-10", today=date(2026, 12, 20)) == -10


def test_days_until_invalid_date():
    with pytest.raises(ValueError):
        days_until("2026-02-30", today=date(2026, 1, 1))

    with pytest.raises(ValueError):
        days_until("25-12-2026", today=date(2026, 1, 1))


def test_cli_days_until_past_date(capsys):
    exit_code = main(["days-until", "2020-01-01"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out.strip() == "This date has already passed."

def test_weekday_name():
    assert weekday_name("2026-12-25") == "Friday"

def test_weekday_name_invalid():
    with pytest.raises(ValueError):
        weekday_name("2026-02-30")

def test_add_days_positive():
    assert add_days("2026-12-20", 15) == "2027-01-04"


def test_add_days_negative():
    assert add_days("2026-12-20", -15) == "2026-12-05"


def test_add_days_zero():
    assert add_days("2026-12-20", 0) == "2026-12-20"


def test_add_days_leap_year():
    assert add_days("2024-02-28", 1) == "2024-02-29"


def test_add_days_invalid_date():
    with pytest.raises(ValueError):
        add_days("2026-02-30", 5)

    with pytest.raises(ValueError):
        add_days("25-12-2026", 5)


def test_add_days_invalid_offset():
    with pytest.raises(ValueError):
        add_days("2026-12-20", 1.5)

    with pytest.raises(ValueError):
        add_days("2026-12-20", True)


def test_add_days_cli(capsys):
    assert main(["add-days", "2026-12-20", "15"]) == 0
    assert capsys.readouterr().out == "2027-01-04\n"


def test_week_number_normal():
    assert week_number("2026-12-29") == "2026-W53"


def test_week_number_iso_year_before_calendar_year():
    assert week_number("2027-01-01") == "2026-W53"


def test_week_number_iso_year_after_calendar_year():
    assert week_number("2025-12-29") == "2026-W01"


@pytest.mark.parametrize("value", ["2026-02-30", "29-12-2026", "not-a-date"])
def test_week_number_invalid(value):
    with pytest.raises(ValueError):
        week_number(value)


def test_week_number_cli(capsys):
    assert main(["week-number", "2026-12-29"]) == 0
    assert capsys.readouterr().out == "2026-W53\n"


def test_week_number_cli_invalid(capsys):
    assert main(["week-number", "not-a-date"]) == 1
    assert "YYYY-MM-DD" in capsys.readouterr().err
def test_working_days_full_week():
    assert working_days("2026-12-21", "2026-12-25") == 5


def test_working_days_includes_endpoints():
    assert working_days("2026-12-25", "2026-12-28") == 2


def test_working_days_weekend_only():
    assert working_days("2026-12-26", "2026-12-27") == 0


def test_working_days_same_day():
    assert working_days("2026-12-21", "2026-12-21") == 1


def test_working_days_invalid_date():
    with pytest.raises(ValueError):
        working_days("2026-02-30", "2026-03-02")


def test_working_days_invalid_format():
    with pytest.raises(ValueError):
        working_days("21-12-2026", "2026-12-25")


def test_working_days_start_after_end():
    with pytest.raises(ValueError):
        working_days("2026-12-28", "2026-12-21")


def test_working_days_cli(capsys):
    assert main(["working-days", "2026-12-21", "2026-12-25"]) == 0
    assert capsys.readouterr().out.strip() == "5"
