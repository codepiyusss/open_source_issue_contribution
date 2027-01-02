"""Simple and compound interest helpers."""

import math


def calculate_interest(
    principal: float,
    rate: float,
    years: float,
    compound: bool = False,
) -> dict:
    """Calculate simple or yearly compound interest.

    Args:
        principal: Starting amount, which must not be negative.
        rate: Annual interest rate as a percent, which must not be negative.
        years: Number of years, which must not be negative.
        compound: If True, compound the interest once per year.

    Returns:
        A dict with ``interest`` and ``total`` rounded to two decimal places.

    Raises:
        ValueError: If a value is not a finite, non-negative number or the
            result overflows.

    Example:
        calculate_interest(10000, 5, 2) returns
        {"interest": 1000.0, "total": 11000.0}.
    """
    for name, value in (("principal", principal), ("rate", rate), ("years", years)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")
        if value < 0:
            raise ValueError(f"Error: {name} must not be negative")

    try:
        if compound:
            total = principal * (1 + rate / 100) ** years
            interest = total - principal
        else:
            interest = principal * rate * years / 100
            total = principal + interest
    except OverflowError:
        raise ValueError("Error: result is too large to calculate") from None

    if not math.isfinite(total) or not math.isfinite(interest):
        raise ValueError("Error: result is too large to calculate")

    return {"interest": round(interest, 2), "total": round(total, 2)}


def calculate_emi(
    principal: float,
    rate: float,
    years: float,
) -> float:
    """Calculate monthly loan EMI, rounded to two decimal places."""
    for name, value in (
        ("principal", principal),
        ("rate", rate),
        ("years", years),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")
        if value < 0:
            raise ValueError(f"Error: {name} must not be negative")

    if years == 0:
        raise ValueError("Error: years must be greater than zero")

    months = years * 12

    if rate == 0:
        emi = principal / months
    else:
        monthly_rate = rate / 12 / 100
        try:
            factor = (1 + monthly_rate) ** months
            emi = principal * monthly_rate * factor / (factor - 1)
        except OverflowError:
            raise ValueError("Error: result is too large to calculate") from None

    if not math.isfinite(emi):
        raise ValueError("Error: result is too large to calculate")

    return round(emi, 2)


def calculate_sip(
    amount: float,
    rate: float,
    years: float,
) -> dict:
    """Estimate the value of a monthly investment (SIP).

    Uses the annuity-due formula with monthly rate ``i = rate / 12 / 100``
    and ``n = years * 12`` monthly contributions:
    ``value = amount * ((1 + i) ** n - 1) / i * (1 + i)``.

    Args:
        amount: Monthly investment amount, which must not be negative.
        rate: Expected annual return as a percent, which must not be negative.
        years: Investment duration in years, which must not be negative.

    Returns:
        A dict with ``invested``, ``value``, and ``gain`` rounded to two
        decimal places.

    Raises:
        ValueError: If any input is not a finite, non-negative number or the
            result overflows.

    Example:
        calculate_sip(5000, 12, 10) returns
        {"invested": 600000.0, "value": 1161695.38, "gain": 561695.38}.
    """
    for name, value in (
        ("amount", amount),
        ("rate", rate),
        ("years", years),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")
        if value < 0:
            raise ValueError(f"Error: {name} must not be negative")

    months = years * 12
    invested = float(amount * months)

    if rate == 0 or months == 0:
        total_value = invested
    else:
        monthly_rate = rate / 12 / 100
        try:
            factor = (1 + monthly_rate) ** months
            total_value = amount * ((factor - 1) / monthly_rate) * (1 + monthly_rate)
        except OverflowError:
            raise ValueError("Error: result is too large to calculate") from None

    if not math.isfinite(invested) or not math.isfinite(total_value):
        raise ValueError("Error: result is too large to calculate")

    invested_rounded = round(invested, 2)
    value_rounded = round(total_value, 2)
    gain_rounded = round(value_rounded - invested_rounded, 2)

    return {
        "invested": invested_rounded,
        "value": value_rounded,
        "gain": gain_rounded,
    }


def calculate_fd(
    principal: float,
    rate: float,
    years: float,
) -> dict:
    """Calculate fixed deposit maturity using quarterly compounding.

    Args:
        principal: Starting amount, which must be greater than zero.
        rate: Annual interest rate as a percent, which must not be negative.
        years: Investment duration in years, which must be greater than zero.

    Returns:
        A dict with ``maturity`` and ``interest`` rounded to two decimal places.

    Raises:
        ValueError: If an input is invalid or the result overflows.

    Example:
        calculate_fd(10000, 4, 0.25) returns
        {"maturity": 10100.0, "interest": 100.0}.
    """
    for name, value in (("principal", principal), ("rate", rate), ("years", years)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")
        if value < 0:
            raise ValueError(f"Error: {name} must not be negative")

    if principal == 0:
        raise ValueError("Error: principal must be greater than zero")

    if years == 0:
        raise ValueError("Error: years must be greater than zero")

    try:
        maturity = principal * (1 + (rate / 400)) ** (4 * years)
        interest = maturity - principal
    except OverflowError:
        raise ValueError("Error: result is too large to calculate") from None

    if not math.isfinite(maturity) or not math.isfinite(interest):
        raise ValueError("Error: result is too large to calculate")

    return {
        "maturity": round(maturity, 2),
        "interest": round(interest, 2)
    }



def calculate_future_cost(
    amount: float,
    rate: float,
    years: float,
) -> float:
    """Calculate future cost of a present amount.

    Args:
        amount: Current amount, which must not be negative.
        rate: Annual inflation rate as a percent, which must not be negative.
        years: Investment duration in years, which must not be negative.

    Returns:
        Future cost rounded to two decimal places.
    """

    for name, value in (
        ("amount", amount),
        ("rate", rate),
        ("years", years),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")

        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")

        if value < 0:
            raise ValueError(f"Error: {name} must not be negative")

    future_cost = amount * (1 + rate / 100) ** years
    return round(future_cost, 2)