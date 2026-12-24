import pytest

from fixit.wordtools import reading_time


def test_reading_time_normal_text():
    assert reading_time("some text here") == 1


def test_reading_time_rounds_up():
    text = " ".join(["word"] * 201)
    assert reading_time(text) == 2


def test_reading_time_custom_wpm():
    assert reading_time("one two three four", wpm=2) == 2


def test_reading_time_empty_text():
    assert reading_time("") == 0
    assert reading_time("   ") == 0


@pytest.mark.parametrize("wpm", [0, -1, 1.5, True, "200"])
def test_reading_time_invalid_wpm(wpm):
    with pytest.raises(ValueError):
        reading_time("some text", wpm)


def test_reading_time_non_string_input():
    with pytest.raises(ValueError, match="text must be a string"):
        reading_time(None)


def test_reading_time_command(capsys):
    from fixit.cli import main

    assert main(["reading-time", "some text here"]) == 0
    assert capsys.readouterr().out == "1 min read\n"


def test_reading_time_command_empty_text(capsys):
    from fixit.cli import main

    assert main(["reading-time", "   "]) == 0
    assert capsys.readouterr().out == "0 min read\n"


def test_reading_time_command_custom_wpm(capsys):
    from fixit.cli import main

    assert main(["reading-time", "--wpm", "2", "one two three four"]) == 0
    assert capsys.readouterr().out == "2 min read\n"
