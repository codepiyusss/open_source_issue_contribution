import random

import pytest

from fixit.cli import main
from fixit.games import (
    ANSWERS,
    check_tictactoe,
    magic_8_ball,
    play_rock_paper_scissors,
)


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


def test_magic_8_ball():
    rng = random.Random(10)

    result = magic_8_ball("Will I pass?", rng)

    assert result in ANSWERS


def test_magic_8_ball_deterministic():
    rng1 = random.Random(10)
    rng2 = random.Random(10)

    result1 = magic_8_ball("Will I pass?", rng1)
    result2 = magic_8_ball("Will I pass?", rng2)

    assert result1 == result2


def test_magic_8_ball_empty_question():
    with pytest.raises(ValueError):
        magic_8_ball("")


@pytest.mark.parametrize(
    ("board", "expected"),
    [
        ("XXXOO----", "X wins"),
        ("OOOXX-X--", "O wins"),
        ("XOXOXOOXO", "Draw"),
        ("X--------", "In progress"),
    ],
)
def test_check_tictactoe(board, expected):
    assert check_tictactoe(board) == expected


@pytest.mark.parametrize(
    "board",
    [
        "XXXX",
        "XXXXXXXXXX",
        "XXXOOO---",
        "ABC------",
    ],
)
def test_check_tictactoe_invalid_board(board):
    with pytest.raises(ValueError):
        check_tictactoe(board)


def test_tictactoe_cli(capsys):
    result = main(["tictactoe", "XXXOO----"])

    captured = capsys.readouterr()

    assert result == 0
    assert captured.out.strip() == "X wins"


def test_tictactoe_cli_invalid_board(capsys):
    result = main(["tictactoe", "XXXOOO---"])

    captured = capsys.readouterr()

    assert result == 1
    assert captured.err.strip() == "Both players cannot win."
