import pytest

from fixit.stats import describe


def test_describe_example_from_issue():
    assert describe([1, 2, 2, 3, 10]) == (3.6, 2.0, 2.0)


def test_describe_returns_floats():
    mean, median, mode = describe([4, 1, 3])
    assert (mean, median, mode) == (8 / 3, 3.0, 1.0)
    assert all(isinstance(value, float) for value in (mean, median, mode))


def test_mode_tie_uses_smallest_value():
    assert describe([5, 1, 5, 1, 9]) == (4.2, 5.0, 1.0)


def test_single_value():
    assert describe([7]) == (7.0, 7.0, 7.0)


def test_empty_input_raises_value_error():
    with pytest.raises(ValueError):
        describe([])


@pytest.mark.parametrize("bad", ["abc", "nan", "inf"])
def test_invalid_number_raises_value_error(bad):
    with pytest.raises(ValueError):
        describe([1, bad])


def test_huge_int_raises_value_error():
    with pytest.raises(ValueError):
        describe([1, 10**400])


def test_cli_prints_stats(capsys):
    from fixit.cli import main

    assert main(["stats", "1", "2", "2", "3", "10"]) == 0
    assert capsys.readouterr().out == "mean=3.6 median=2.0 mode=2.0\n"
