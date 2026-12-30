def apply_discount(amount: float, discount_rate: float) -> float:
    """
    Apply discount to an amount.

    discount_rate should be a decimal:
    0.15 means 15% discount.
    """
    if discount_rate < 0 or discount_rate > 1:
        raise ValueError("Discount rate must be between 0 and 1")

    return amount * (1 - discount_rate)


def apply_tax(amount: float, tax_rate: float) -> float:
    """
    Add tax to an already-discounted amount.
    """
    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative")

    return amount * (1 + tax_rate)