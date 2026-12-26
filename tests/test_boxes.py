import pytest

from fixit.boxes import draw_box


def test_draw_box():
    assert draw_box("Hello") == (
        "+-------+\n"
        "| Hello |\n"
        "+-------+"
    )


def test_draw_box_empty_text():
    assert draw_box("") == (
        "+--+\n"
        "|  |\n"
        "+--+"
    )


def test_draw_box_unicode():
    assert draw_box("Hi 😊") == (
        "+------+\n"
        "| Hi 😊 |\n"
        "+------+"
    )


def test_draw_box_multiline_raises_value_error():
    with pytest.raises(ValueError):
        draw_box("Hello\nWorld")


def test_draw_box_non_string_raises_value_error():
    with pytest.raises(ValueError):
        draw_box(123)
