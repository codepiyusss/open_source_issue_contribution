import pytest

from fixit.wordtools import acronym


@pytest.mark.parametrize(
    ("phrase", "expected"),
    [
        ("portable network graphics", "PNG"),
        ("  portable   network  graphics  ", "PNG"),
        ("least Squares", "LS"),
        ("", ""),
        ("   ", ""),
    ],
)
def test_acronym_values(phrase, expected):
    assert acronym(phrase) == expected


def test_acronym_rejects_non_string():
    with pytest.raises(ValueError):
        acronym(None)
