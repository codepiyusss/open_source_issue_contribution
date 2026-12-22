import pytest

from fixit.cli import main
from fixit.tables import times_table


def test_times_table_normal_input():
    assert times_table(7, 3) == ["7 x 1 = 7", "7 x 2 = 14", "7 x 3 = 21"]


def test_times_table_defaults_to_ten_rows():
    lines = times_table(7)

    assert len(lines) == 10
    assert lines[0] == "7 x 1 = 7"
    assert lines[-1] == "7 x 10 = 70"


def test_times_table_zero_and_negative_numbers():
    assert times_table(0, 2) == ["0 x 1 = 0", "0 x 2 = 0"]
    assert times_table(-3, 2) == ["-3 x 1 = -3", "-3 x 2 = -6"]


@pytest.mark.parametrize("up_to", [0, -1, 101])
def test_times_table_up_to_out_of_range_raises_value_error(up_to):
    with pytest.raises(ValueError):
        times_table(7, up_to)


@pytest.mark.parametrize(
    "args",
    [
        ("7", 3),
        (7.5, 3),
        (True, 3),
        (7, "3"),
        (7, 3.5),
        (7, False),
    ],
)
def test_times_table_non_integer_input_raises_value_error(args):
    with pytest.raises(ValueError):
        times_table(*args)


def test_cli_times_table_normal_input(capsys):
    result = main(["times-table", "7", "--up-to", "3"])

    assert result == 0
    assert capsys.readouterr().out == "7 x 1 = 7\n7 x 2 = 14\n7 x 3 = 21\n"


def test_cli_times_table_defaults_to_ten_rows(capsys):
    result = main(["times-table", "7"])

    assert result == 0
    assert len(capsys.readouterr().out.splitlines()) == 10


def test_cli_times_table_up_to_out_of_range_fails(capsys):
    result = main(["times-table", "7", "--up-to", "0"])

    assert result == 1
    assert "between 1 and 100" in capsys.readouterr().err
