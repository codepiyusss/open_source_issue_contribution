import pytest

from fixit.cli import main
from fixit.htmltools import html_escape, html_unescape


def test_html_escape_normal_input():
    assert html_escape("<b>Tom & Jerry</b>") == "&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;"


def test_html_escape_escapes_quotes():
    assert html_escape('"x"') == "&quot;x&quot;"


def test_html_unescape_normal_input():
    assert html_unescape("&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;") == "<b>Tom & Jerry</b>"


def test_html_round_trip():
    text = '<a href="x">&amp;</a>'
    assert html_unescape(html_escape(text)) == text


@pytest.mark.parametrize("value", ["", None, 42])
def test_html_escape_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        html_escape(value)


@pytest.mark.parametrize("value", ["", None, 42])
def test_html_unescape_invalid_input_raises_value_error(value):
    with pytest.raises(ValueError):
        html_unescape(value)


def test_cli_html_escape_normal_input(capsys):
    result = main(["html-escape", "<b>Tom & Jerry</b>"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;"


def test_cli_html_escape_unescape_flag(capsys):
    result = main(["html-escape", "&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;", "--unescape"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "<b>Tom & Jerry</b>"


def test_cli_html_escape_empty_input_fails(capsys):
    result = main(["html-escape", ""])

    assert result == 1
    assert "non-empty string" in capsys.readouterr().err
