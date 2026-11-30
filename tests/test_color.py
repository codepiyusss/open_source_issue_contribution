import pytest

from fixit import color


def test_rgb_to_hsv():
    assert color.rgb_to_hsv(255, 0, 0) == (0, 100, 100)


def test_rgb_to_hsl():
    assert color.rgb_to_hsl(255, 0, 0) == (0, 100, 50)


def test_rgb_to_hex():
    assert color.rgb_to_hex(255, 255, 255) == "#FFFFFF"


def test_hex_to_rgb():
    assert color.hex_to_rgb("FFFFFF") == (255, 255, 255)
    assert color.hex_to_rgb("#F00") == (255, 0, 0)


def test_round_trip():
    assert color.rgb_to_hex(*color.hex_to_rgb("#1A2B3C")) == "#1A2B3C"


def test_rgb_out_of_range():
    with pytest.raises(ValueError):
        color.rgb_to_hex(256, 0, 0)


def test_bad_hex():
    with pytest.raises(ValueError):
        color.hex_to_rgb("#12")
    with pytest.raises(ValueError):
        color.hex_to_rgb("GGGGGG")