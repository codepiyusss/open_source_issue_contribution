"""Helpers for splitting a bill with a tip."""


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
