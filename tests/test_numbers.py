"""Tests for the gcd/lcm helper."""

import pytest

from fixit import numbers

from fixit.numbers import gcd_lcm

from fixit.numbers import digit_sum

from fixit.numbers import pascal_triangle

from fixit.numbers import divisors, prime_factors


def test_digit_sum_normal():
    assert digit_sum(1234) == 10


def test_digit_sum_zero():
    assert digit_sum(0) == 0


def test_digit_sum_single_digit():
    assert digit_sum(7) == 7


def test_digit_sum_root():
    assert digit_sum(9875, root=True) == 2


def test_digit_sum_root_single_digit():
    assert digit_sum(5, root=True) == 5


def test_digit_sum_negative():
    with pytest.raises(ValueError):
        digit_sum(-123)


def test_digit_sum_invalid_type():
    with pytest.raises(ValueError):
        digit_sum("123")


def test_digit_sum_bool():
    with pytest.raises(ValueError):
        digit_sum(True)


def test_gcd_and_lcm_of_normal_numbers():
    assert gcd_lcm(12, 18) == (6, 36)
    assert gcd_lcm(7, 13) == (1, 91)


def test_gcd_and_lcm_when_one_divides_the_other():
    assert gcd_lcm(4, 8) == (4, 8)
    assert gcd_lcm(1, 9) == (1, 9)


def test_gcd_and_lcm_of_equal_numbers():
    assert gcd_lcm(5, 5) == (5, 5)


@pytest.mark.parametrize("a, b", [(0, 5), (5, 0), (-3, 6), (6, -3), (2.5, 4)])
def test_invalid_input_raises_value_error(a, b):
    with pytest.raises(ValueError):
        gcd_lcm(a, b)

def test_pascal_triangle_one_row():
    assert numbers.pascal_triangle(1) == [[1]]


def test_pascal_triangle_four_rows():
    assert numbers.pascal_triangle(4) == [
        [1],
        [1, 1],
        [1, 2, 1],
        [1, 3, 3, 1],
    ]


def test_pascal_triangle_thirty_rows():
    rows = numbers.pascal_triangle(30)

    assert len(rows) == 30
    assert rows[0] == [1]
    assert rows[-1][0] == 1
    assert rows[-1][-1] == 1


@pytest.mark.parametrize("n", [0, -1, 31, 100])
def test_pascal_triangle_invalid_input(n):
    with pytest.raises(ValueError):
        numbers.pascal_triangle(n)


def test_factorial_normal():
    assert numbers.factorial(5) == 120
    assert numbers.factorial(10) == 3628800


@pytest.mark.parametrize("n", [0, 1])
def test_factorial_edge_cases(n):
    assert numbers.factorial(n) == 1


def test_factorial_upper_bound():
    assert len(str(numbers.factorial(1000))) == 2568


@pytest.mark.parametrize("n", [-1, -10, 1001, True, "5", 2.5])
def test_factorial_invalid_input(n):
    with pytest.raises(ValueError):
        numbers.factorial(n)


def test_divisors_of_28():
    assert divisors(28) == [1, 2, 4, 7, 14, 28]


def test_divisors_of_one():
    assert divisors(1) == [1]


def test_divisors_of_prime():
    assert divisors(7) == [1, 7]


def test_divisors_rejects_zero():
    with pytest.raises(ValueError):
        divisors(0)

def test_prime_factors_of_84():
    assert prime_factors(84) == [2, 2, 3, 7]


def test_prime_factors_of_prime():
    assert prime_factors(13) == [13]


def test_prime_factors_of_two():
    assert prime_factors(2) == [2]


@pytest.mark.parametrize("n", [0, 1, -12])
def test_prime_factors_rejects_below_two(n):
    with pytest.raises(ValueError):
        prime_factors(n)
