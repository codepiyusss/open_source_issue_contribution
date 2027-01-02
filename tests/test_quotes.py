import random

from fixit.cli import main
from fixit.quotes import QUOTES, random_quote


def test_enough_quotes():
    assert len(QUOTES) >= 20
    assert all(q and a for q, a in QUOTES)


def test_seeded_is_deterministic():
    assert random_quote(random.Random(1)) == random_quote(random.Random(1))


def test_quote_command(capsys):
    assert main(["quote"]) == 0
    out = capsys.readouterr().out
    assert any(q in out and a in out for q, a in QUOTES)