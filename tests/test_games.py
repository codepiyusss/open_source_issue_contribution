
import random

import pytest

from fixit.cli import main
from fixit.games import play_rock_paper_scissors

def test_rock_paper_scissors_cli(capsys):
    result = main(["rps", "rock"])

    captured = capsys.readouterr()

    assert result == 0
    assert "You: rock" in captured.out
    assert "Computer:" in captured.out
    assert any(
        outcome in captured.out
        for outcome in ("You win", "You lose", "Draw")
    )


def test_rock_paper_scissors_cli_invalid_choice():
    with pytest.raises(SystemExit) as exc_info:
        main(["rps", "invalid"])

    assert exc_info.value.code == 2


def test_rock_paper_scissors_win():
    computer_choice, result = play_rock_paper_scissors(
        "rock", random.Random(5)
    )

    assert computer_choice == "scissors"
    assert result == "You win"


def test_rock_paper_scissors_lose():
    computer_choice, result = play_rock_paper_scissors(
        "rock", random.Random(0)
    )

    assert computer_choice == "paper"
    assert result == "You lose"


def test_rock_paper_scissors_draw():
    computer_choice, result = play_rock_paper_scissors(
        "rock", random.Random(1)
    )

    assert computer_choice == "rock"
    assert result == "Draw"


@pytest.mark.parametrize("choice", ["invalid", "", "ROCK"])
def test_rock_paper_scissors_invalid_choice(choice):
    with pytest.raises(ValueError):
        play_rock_paper_scissors(choice, random.Random(1))
