import pytest

from fixit.calendars import month_calendar


def test_month_calendar_shows_month_name_and_days():
    result = month_calendar(2026, 12)

    assert "December 2026" in result
    assert "Mo Tu We Th Fr Sa Su" in result
    assert "25" in result.split()


@pytest.mark.parametrize(("year", "month"), [(1, 1), (9999, 12)])
def test_month_calendar_boundary_values(year, month):
    assert month_calendar(year, month).strip()


@pytest.mark.parametrize("month", [0, 13, -1])
def test_month_calendar_invalid_month(month):
    with pytest.raises(ValueError, match="month must be between 1 and 12"):
        month_calendar(2026, month)


@pytest.mark.parametrize("year", [0, 10000])
def test_month_calendar_invalid_year(year):
    with pytest.raises(ValueError, match="year must be between 1 and 9999"):
        month_calendar(year, 12)
