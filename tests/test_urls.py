import pytest

from fixit.cli import main
from fixit.urls import url_decode, url_encode


def test_url_encode_normal_input():
    assert url_encode("hello world&x") == "hello%20world%26x"


def test_url_encode_keeps_unreserved_characters():
    assert url_encode("abc-123_~.") == "abc-123_~."


def test_url_decode_normal_input():
    assert url_decode("hello%20world%26x") == "hello world&x"


def test_url_round_trip():
    text = "a/b?c=d&e f"
    assert url_decode(url_encode(text)) == text


@pytest.mark.parametrize("value", ["", None, 42])
def test_url_encode_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        url_encode(value)


@pytest.mark.parametrize("value", ["", None, 42, "%zz", "100%", "%2"])
def test_url_decode_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        url_decode(value)


def test_cli_url_encode_normal_input(capsys):
    result = main(["url-encode", "hello world&x"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "hello%20world%26x"


def test_cli_url_decode_normal_input(capsys):
    result = main(["url-decode", "hello%20world%26x"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "hello world&x"


def test_cli_url_decode_invalid_percent_fails(capsys):
    result = main(["url-decode", "%zz"])

    assert result == 1
    assert "invalid percent-encoding" in capsys.readouterr().err
