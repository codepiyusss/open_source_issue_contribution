"""Helpers for splitting a bill with a tip, calculating GST and applying discounts."""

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


def apply_discount(price: float, discount_percent: float) -> dict:
    """Return the final price and the amount saved after a discount.

    Args:
        price: Original price, which must be 0 or more.
        discount_percent: Discount percentage, which must be between 0 and 100.

    Returns:
        A dict with ``final`` price and ``saved`` amount, both rounded to
        2 decimal places.

    Raises:
        ValueError: If either value is not a finite number, if the price is
            negative, or if the discount is outside 0-100.
    """
    for name, value in (("price", price), ("discount", discount_percent)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number, got {value!r}")
        if not math.isfinite(value):
            raise ValueError(f"Error: {name} must be finite, got {value!r}")
    if price < 0:
        raise ValueError("Price must not be negative")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100")

    saved = price * discount_percent / 100
    final = price - saved
    return {"final": round(final, 2), "saved": round(saved, 2)}
def calculate_fuel_cost(
    distance: float, mileage: float, price: float
) -> dict:
    """Return the fuel required and estimated fuel cost.

    Raises ValueError if any input is not a positive finite number.
    """
    for name, value in (
        ("distance", distance),
        ("mileage", mileage),
        ("price", price),
    ):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"Error: {name} must be a number")
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name.capitalize()} must be greater than zero")

    liters = distance / mileage
    cost = liters * price

    return {
        "liters": round(liters, 2),
        "cost": round(cost, 2),
    }