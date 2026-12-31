import pytest

from fixit.calc import calculate
from fixit.cli import main


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("2 + 3 * 4", 14),
        ("(2 + 3) * 4", 20),
        ("10 - 3", 7),
        ("10 / 4", 2.5),
        ("10 // 3", 3),
        ("10 % 3", 1),
        ("2 ** 3", 8),
        ("-5 + 2", -3),
        ("2 ** -3", 0.125),
        ("-2 ** 2", -4),
    ],
)
def test_calculate_valid_expressions(expression, expected):
    assert calculate(expression) == expected


@pytest.mark.parametrize(
    "expression",
    [
        "",
        "   ",
        "hello",
        "x + 1",
        "__import__('os')",
        "print('hello')",
        "2 +",
        "2 ** 2.5",
        "1 / 0",
        "1 // 0",
        "1 % 0",
        "9 ** 9 ** 9",
        "2 ** 1001",
        "2 ** 4096",
        "1 + " * 60 + "1",
        "1" * 257,
        "True",
        "'hello'",
        "2 > 1",
        "[1, 2, 3]",
    ],
)
def test_calculate_rejects_invalid_expressions(expression):
    with pytest.raises(ValueError):
        calculate(expression)


def test_calculate_rejects_boolean_values():
    with pytest.raises(ValueError, match="numeric constants"):
        calculate("True")


def test_calculate_rejects_function_calls():
    with pytest.raises(ValueError, match="unsupported expression"):
        calculate("__import__('os')")


def test_calculate_handles_division_by_zero():
    with pytest.raises(ValueError, match="division by zero"):
        calculate("10 / 0")


def test_calculate_rejects_non_finite_results():
    with pytest.raises(ValueError, match="finite"):
        calculate("1e309")


def test_calculate_rejects_unsupported_unary_plus():
    with pytest.raises(ValueError, match="unsupported unary operator"):
        calculate("+5")


def test_calc_command_prints_result(capsys):
    assert main(["calc", "2 + 3 * 4"]) == 0
    assert capsys.readouterr().out == "14\n"


def test_calc_command_handles_division_by_zero(capsys):
    assert main(["calc", "10 / 0"]) == 1
    assert "division by zero" in capsys.readouterr().err


def test_calc_command_rejects_code_execution(capsys):
    assert main(["calc", "__import__('os')"]) == 1
    assert "Error:" in capsys.readouterr().err
