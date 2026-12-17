"""Helpers for splitting a bill with a tip and calculating GST."""

import math


def split_bill(amount: float, percent: float = 10, people: int = 1) -> dict:
    """Return the tip, total and per-person share for a bill.

    Values are rounded to 2 decimal places. Raises ValueError for a negative
    amount or percent, or when people is less than 1.
    """
    if amount < 0:
        raise ValueError("Amount must not be negative")
    if percent < 0:
        raise ValueError("Percent must not be negative")
    if people < 1:
        raise ValueError("People must be at least 1")

    tip = amount * percent / 100
    total = amount + tip
    return {
        "tip": round(tip, 2),
        "total": round(total, 2),
        "per_person": round(total / people, 2),
    }


def calculate_gst(amount: float, rate: float = 18, inclusive: bool = False) -> dict:
    """Return the GST and total for an amount.

    Values are rounded to 2 decimal places. When ``inclusive`` is True the
    amount already includes GST and the base is derived from it. Raises
    ValueError for a negative or non-finite amount or rate.
    """
    for name, value in (("amount", amount), ("rate", rate)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")
        if value < 0:
            raise ValueError(f"{name.capitalize()} must not be negative")

    if inclusive:
        base = amount / (1 + rate / 100)
        gst = amount - base
        total = amount
    else:
        gst = amount * rate / 100
        total = amount + gst

    return {"gst": round(gst, 2), "total": round(total, 2)}
