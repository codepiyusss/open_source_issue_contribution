import pytest

from fixit.htmltools import html_escape


def test_html_escape_basic():
    assert html_escape("<b>Tom & Jerry</b>") == (
        "&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;"
    )


def test_html_escape_quotes():
    assert html_escape('"Hello"') == "&quot;Hello&quot;"


def test_html_escape_empty_string():
    with pytest.raises(ValueError):
        html_escape("")


def test_html_unescape():
    assert html_escape(
        "&lt;b&gt;Tom &amp; Jerry&lt;/b>",
        unescape=True,
    ) == "<b>Tom & Jerry</b>"


def test_html_escape_invalid_input():
    with pytest.raises(ValueError):
        html_escape(123)


def test_html_escape_invalid_unescape_flag():
    with pytest.raises(ValueError):
        html_escape("Hello", unescape="yes")