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


def calculate_cagr(
    start: float,
    end: float,
    years: float,
) -> float:
    """Calculate compound annual growth rate as a percent.

    CAGR = (end / start) ** (1 / years) - 1, rounded to two decimal
    places. All three values must be greater than zero.

    Example:
        calculate_cagr(1000, 2000, 5) returns 14.87.
    """
    for name, value in (("start", start), ("end", end), ("years", years)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")
        if value <= 0:
            raise ValueError(f"Error: {name} must be greater than zero")

    try:
        cagr = ((end / start) ** (1 / years) - 1) * 100
    except OverflowError:
        raise ValueError("Error: result is too large to calculate") from None

    if not math.isfinite(cagr):
        raise ValueError("Error: result is too large to calculate")

    return round(cagr, 2)
