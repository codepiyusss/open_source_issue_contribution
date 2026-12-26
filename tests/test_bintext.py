import pytest

from fixit.bintext import decode, encode


def test_encode():
    assert encode("Hi") == "01001000 01101001"


def test_decode():
    assert decode("01001000 01101001") == "Hi"


def test_unicode_round_trip():
    text = "Hello \u0928\u092e\u0938\u094d\u0924\u0947"
    assert decode(encode(text)) == text


def test_empty_string():
    assert encode("") == ""
    assert decode("") == ""


@pytest.mark.parametrize("binary", [
    "0100100",
    "0100100X",
    "01001000 12345678",
])
def test_invalid_binary(binary):
    with pytest.raises(ValueError):
        decode(binary)


def test_invalid_utf8():
    with pytest.raises(ValueError):
        decode("11111111")
