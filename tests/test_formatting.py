
import pytest

from fixit.formatting import indian_format


def test_indian_format_normal_number():
    assert indian_format(1234567) == "12,34,567"


def test_indian_format_large_number():
    assert indian_format(123456789) == "12,34,56,789"


def test_indian_format_small_number():
    assert indian_format(123) == "123"


def test_indian_format_zero():
    assert indian_format(0) == "0"


def test_indian_format_negative_number():
    assert indian_format(-1234567) == "-12,34,567"


def test_indian_format_invalid_string():
    with pytest.raises(ValueError):
        indian_format("1234567")


def test_indian_format_float():
    with pytest.raises(ValueError):
        indian_format(1234.56)


def test_indian_format_boolean():
    with pytest.raises(ValueError):
        indian_format(True)
