import pytest

from cart import CartItem, calculate_total


def test_basic_cart_subtotal():
    items = [
        CartItem("Laptop", 100.0, 1),
        CartItem("Mouse", 50.0, 2),
    ]

    result = calculate_total(
        items,
        discount_percent=0.0,
        tax_rate=0.0,
    )

    assert result == 200.0


def test_discount_and_tax_order():
    items = [
        CartItem("Keyboard", 100.0, 1),
    ]

    result = calculate_total(
        items,
        discount_percent=20.0,
        tax_rate=0.10,
    )

    # 100 - 20% = 80
    # 80 + 10% tax = 88
    assert result == 88.0


def test_multi_item_cart_with_discount():
    items = [
        CartItem("Product A", 25.0, 2),
        CartItem("Product B", 50.0, 1),
    ]

    result = calculate_total(
        items,
        discount_percent=10.0,
        tax_rate=0.0,
    )

    # Subtotal = 2*25 + 1*50 = 100
    # After 10% discount = 90
    assert result == 90.0


def test_empty_cart_returns_zero():
    items = []

    result = calculate_total(
        items,
        discount_percent=0.0,
        tax_rate=0.10,
    )

    assert result == 0.0