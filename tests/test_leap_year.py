import pytest
from fixit import dates
from fixit.cli import build_parser, main

def test_is_leap_year_function():
    assert hasattr(dates, "is_leap_year"), "fixit/dates.py should have an is_leap_year function"
    assert dates.is_leap_year(2024) is True
    assert dates.is_leap_year(1900) is False
    assert dates.is_leap_year(2000) is True
    assert dates.is_leap_year(2023) is False

def test_leap_year_cli():
    parser = build_parser()
    args = parser.parse_args(["leap-year", "2024"])
    assert args.command == "leap-year"
    assert args.year == "2024"

    assert main(["leap-year", "2024"]) == 0
