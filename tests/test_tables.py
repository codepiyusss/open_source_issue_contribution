import pytest

from fixit.tables import multiplication_table


def test_multiplication_table_basic():
    assert multiplication_table(7, 3) == [
        "7 x 1 = 7",
        "7 x 2 = 14",
        "7 x 3 = 21",
    ]


def test_multiplication_table_default():
    result = multiplication_table(5)
    assert len(result) == 10
    assert result[0] == "5 x 1 = 5"
    assert result[-1] == "5 x 10 = 50"


def test_multiplication_table_one():
    assert multiplication_table(9, 1) == ["9 x 1 = 9"]


@pytest.mark.parametrize("up_to", [0, -1, 101])
def test_multiplication_table_invalid_limit(up_to):
    with pytest.raises(ValueError):
        multiplication_table(7, up_to)
