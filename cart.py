from dataclasses import dataclass

from pricing import apply_discount, apply_tax


@dataclass
class CartItem:
    name: str
    unit_price: float
    quantity: int


def calculate_total(
    items: list[CartItem],
    discount_percent: float = 0.0,
    tax_rate: float = 0.10,
) -> float:

    # Calculate subtotal
    subtotal = sum(
        item.unit_price * item.quantity
        for item in items
    )

    # BUG 1: Percentage is not converted into decimal.
    discounted_total = apply_discount(
        subtotal,
        discount_percent / 100
    )

    # BUG 2: Tax should be applied after discount.
    total = apply_tax(
        discounted_total,
        tax_rate
    )

    return round(total, 2)