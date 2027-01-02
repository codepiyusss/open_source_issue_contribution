"""Tests for the quadratic equation solver."""

import pytest

from fixit.equations import solve_quadratic


def test_quadratic_two_real_roots():
    assert solve_quadratic(1, -3, 2) == (2.0, 1.0)


def test_quadratic_repeated_root():
    assert solve_quadratic(1, -2, 1) == (1.0, 1.0)


def test_quadratic_complex_roots():
    x1, x2 = solve_quadratic(1, 0, 1)
    assert x1 == 1j
    assert x2 == -1j


def test_quadratic_zero_a_raises():
    with pytest.raises(ValueError):
        solve_quadratic(0, 2, 1)
