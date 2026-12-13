import argparse

import pytest

from fixit.cli import build_parser, main


def _parser_command_names():
    subparsers = next(
        action
        for action in build_parser()._actions
        if isinstance(action, argparse._SubParsersAction)
    )
    return list(subparsers.choices)


def test_completion_bash_prints_complete_builtin(capsys):
    result = main(["completion", "bash"])
    output = capsys.readouterr().out

    assert result == 0
    assert output.startswith("complete -W '")
    assert output.rstrip().endswith("' fixit")


def test_completion_bash_lists_known_commands(capsys):
    main(["completion", "bash"])
    output = capsys.readouterr().out
    word_list = output.split("'")[1].split()

    for name in ("wc", "convert", "password", "morse", "list", "completion"):
        assert name in word_list


def test_completion_bash_lists_every_parser_command(capsys):
    main(["completion", "bash"])
    word_list = capsys.readouterr().out.split("'")[1].split()

    assert sorted(word_list) == sorted(_parser_command_names())


def test_completion_rejects_unknown_shell(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["completion", "zsh"])

    assert exc.value.code == 2
    assert "invalid choice" in capsys.readouterr().err
