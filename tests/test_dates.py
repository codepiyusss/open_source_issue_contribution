from datetime import date

import pytest

from fixit.cli import main
from fixit.dates import days_until, weekday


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


def test_weekday_normal_input():
    assert weekday("2026-12-25") == "Friday"
    assert weekday("2000-01-01") == "Saturday"


@pytest.mark.parametrize(
    "value",
    ["2026-02-30", "2026-13-01", "25-12-2026", "2026/12/25", "", None],
)
def test_weekday_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        weekday(value)


def test_cli_weekday_normal_input(capsys):
    exit_code = main(["weekday", "2026-12-25"])

    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "Friday"


def test_cli_weekday_invalid_date_fails(capsys):
    exit_code = main(["weekday", "2026-13-01"])

    assert exit_code == 1
    assert "YYYY-MM-DD" in capsys.readouterr().err
