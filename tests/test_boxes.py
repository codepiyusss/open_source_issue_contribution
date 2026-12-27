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
    assert draw_box("Hi \U0001F60A") == (
        "+-------+\n"
        "| Hi \U0001F60A |\n"
        "+-------+"
    )


def test_draw_box_multiline_raises_value_error():
    with pytest.raises(ValueError):
        draw_box("Hello\nWorld")


def test_draw_box_non_string_raises_value_error():
    with pytest.raises(ValueError):
        draw_box(123)

def test_draw_box_emoji_alignment():
    result = draw_box("😊")
    assert result == (
        "+----+\n"
        "| 😊 |\n"
        "+----+"
    )


def test_draw_box_cjk_alignment():
    result = draw_box("你好")
    assert result == (
        "+------+\n"
        "| 你好 |\n"
        "+------+"
    )


def test_draw_box_combining_character():
    result = draw_box("e\u0301")
    assert result == (
        "+---+\n"
        "| e\u0301 |\n"
        "+---+"
    )


def test_draw_box_non_printable_raises_value_error():
    with pytest.raises(ValueError, match="non-printable"):
        draw_box("Hello\tWorld")