"""Safely evaluate basic mathematical expressions."""

from __future__ import annotations

import ast
import math
import operator

MAX_EXPRESSION_LENGTH = 256
MAX_AST_NODES = 100
MAX_INTEGER_BITS = 4096
MAX_EXPONENT = 1000

_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}


def _check_result(value: float) -> int | float:
    """Check that a calculation result is within safe limits.

    Args:
        value: The numeric result to validate.

    Raises:
        ValueError: If the integer is too large or the float is not finite.

    Returns:
        The validated numeric result.
    """
    if isinstance(value, int):
        if value.bit_length() > MAX_INTEGER_BITS:
            raise ValueError("Error: result is too large")
    elif not math.isfinite(value):
        raise ValueError("Error: result must be finite")

    return value


def _evaluate(node: ast.AST) -> int | float:
    """Evaluate an allowed AST node without executing arbitrary code.

    Supported nodes include numeric constants, unary minus,
    and basic arithmetic operations.

    Args:
        node: The AST node to evaluate.

    Raises:
        ValueError: If the node contains an unsupported expression,
            operator, or unsafe mathematical operation.

    Returns:
        The result of evaluating the node.
    """
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)

    if isinstance(node, ast.Constant):
        value = node.value

        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Error: only numeric constants are allowed")

        return _check_result(value)

    if isinstance(node, ast.UnaryOp):
        if not isinstance(node.op, ast.USub):
            raise ValueError("Error: unsupported unary operator")

        return _check_result(-_evaluate(node.operand))

    if isinstance(node, ast.BinOp):
        operation = _BINARY_OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Error: unsupported operator")

        left = _evaluate(node.left)
        right = _evaluate(node.right)

        if isinstance(node.op, ast.Pow):
            if not isinstance(right, int) or abs(right) > MAX_EXPONENT:
                raise ValueError("Error: exponent is too large")

            if isinstance(left, int) and right > 0:
                estimated_bits = abs(left).bit_length() * right

                if estimated_bits > MAX_INTEGER_BITS:
                    raise ValueError("Error: result is too large")

        try:
            result = operation(left, right)
        except ZeroDivisionError as exc:
            raise ValueError("Error: division by zero") from exc
        except (OverflowError, ValueError) as exc:
            raise ValueError(f"Error: invalid mathematical operation: {exc}") from exc

        return _check_result(result)

    raise ValueError(f"Error: unsupported expression: {type(node).__name__}")


def calculate(expression: str) -> int | float:
    """Safely evaluate a basic mathematical expression.

    Supported operations:
        - Addition (+)
        - Subtraction (-)
        - Multiplication (*)
        - Division (/)
        - Floor division (//)
        - Modulo (%)
        - Exponentiation (**)
        - Unary minus (-)
        - Parentheses

    Args:
        expression: The mathematical expression to evaluate.

    Raises:
        ValueError: If the expression is empty, invalid, too complex,
            contains unsupported operations, or exceeds safety limits.

    Returns:
        The calculated numeric result.
    """
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Error: expression cannot be empty")

    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError("Error: expression is too long")

    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, ValueError, RecursionError) as exc:
        raise ValueError("Error: invalid mathematical expression") from exc

    if sum(1 for _ in ast.walk(tree)) > MAX_AST_NODES:
        raise ValueError("Error: expression is too complex")

    return _evaluate(tree)
