import pytest

from fixit.cli import main
from fixit.colors import convert_color, hex_to_rgb, rgb_to_hex


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("#ff8800", "rgb(255, 136, 0)"),
        ("#000000", "rgb(0, 0, 0)"),
        ("#FFFFFF", "rgb(255, 255, 255)"),
        ("255,136,0", "#ff8800"),
        ("0,0,0", "#000000"),
    ],
)
def test_convert_color_values(value, expected):
    assert convert_color(value) == expected


def test_hex_and_rgb_helpers_round_trip():
    assert hex_to_rgb("#ff8800") == (255, 136, 0)
    assert rgb_to_hex(255, 136, 0) == "#ff8800"


@pytest.mark.parametrize(
    "value",
    ["#ff88", "#gg8800", "ff8800", "255,136", "255,136,0,1", "256,0,0", "-1,0,0", "a,b,c", ""],
)
def test_invalid_color_raises_value_error(value):
    with pytest.raises(ValueError):
        convert_color(value)


def test_rgb_component_above_255_raises_value_error():
    with pytest.raises(ValueError, match="between 0 and 255"):
        convert_color("300,0,0")


def test_color_command_prints_result(capsys):
    assert main(["color", "#ff8800"]) == 0
    assert capsys.readouterr().out.strip() == "rgb(255, 136, 0)"

    assert main(["color", "255,136,0"]) == 0
    assert capsys.readouterr().out.strip() == "#ff8800"
