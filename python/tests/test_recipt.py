import pytest
from receipt import Receipt, ReceiptItem
from model_objects import Product, Discount


def test_create_receipt_item(toothbrush: Product) -> None:
    """Test creating a receipt item"""
    item = ReceiptItem(toothbrush, 2, 0.99, 1.98)

    assert item.product == toothbrush
    assert item.quantity == 2
    assert item.price == 0.99
    assert item.total_price == 1.98


def test_receipt_item_with_fractional_quantity(apples: Product) -> None:
    """Test receipt item with fractional quantity"""
    item = ReceiptItem(apples, 2.5, 1.99, 4.975)

    assert item.quantity == 2.5
    assert item.total_price == pytest.approx(4.975, 0.001)


def test_create_empty_receipt() -> None:
    """Test creating an empty receipt"""
    receipt = Receipt()

    assert len(receipt.items) == 0
    assert len(receipt.discounts) == 0
    assert receipt.total_price() == 0.0


def test_add_product_to_receipt(toothbrush: Product) -> None:
    """Test adding a product to receipt"""
    receipt = Receipt()
    receipt.add_product(toothbrush, 1, 0.99, 0.99)

    assert len(receipt.items) == 1
    assert receipt.items[0].product == toothbrush
    assert receipt.total_price() == 0.99


def test_add_multiple_products_to_receipt(toothbrush: Product, apples: Product) -> None:
    """Test adding multiple products to receipt"""
    receipt = Receipt()
    receipt.add_product(toothbrush, 2, 0.99, 1.98)
    receipt.add_product(apples, 1.5, 1.99, 2.985)

    assert len(receipt.items) == 2
    assert receipt.total_price() == pytest.approx(4.965, 0.01)


def test_add_discount_to_receipt(toothbrush: Product) -> None:
    """Test adding a discount to receipt"""
    receipt = Receipt()
    receipt.add_product(toothbrush, 3, 0.99, 2.97)

    discount = Discount(toothbrush, "3 for 2", -0.99)
    receipt.add_discount(discount)

    assert len(receipt.discounts) == 1
    assert receipt.total_price() == pytest.approx(1.98, 0.01)


def test_add_multiple_discounts(toothbrush: Product, cola: Product) -> None:
    """Test adding multiple discounts to receipt"""
    receipt = Receipt()
    receipt.add_product(toothbrush, 3, 0.99, 2.97)
    receipt.add_product(cola, 2, 1.50, 3.00)

    discount1 = Discount(toothbrush, "3 for 2", -0.99)
    discount2 = Discount(cola, "2 for 2.50", -0.50)
    receipt.add_discount(discount1)
    receipt.add_discount(discount2)

    assert len(receipt.discounts) == 2
    assert receipt.total_price() == pytest.approx(4.48, 0.01)


def test_receipt_items_property_returns_copy(toothbrush: Product) -> None:
    """Test that items property returns a copy, not original list"""
    receipt = Receipt()
    receipt.add_product(toothbrush, 1, 0.99, 0.99)

    items = receipt.items
    items.append("fake item")

    assert len(receipt.items) == 1


def test_receipt_discounts_property_returns_copy(toothbrush: Product) -> None:
    """Test that discounts property returns a copy, not original list"""
    receipt = Receipt()
    discount = Discount(toothbrush, "3 for 2", -0.99)
    receipt.add_discount(discount)

    discounts = receipt.discounts
    discounts.append("fake discount")

    assert len(receipt.discounts) == 1


def test_total_price_with_only_discounts(toothbrush: Product) -> None:
    """Test total price calculation with discounts but no items (edge case)"""
    receipt = Receipt()
    discount = Discount(toothbrush, "Special", -1.00)
    receipt.add_discount(discount)

    assert receipt.total_price() == -1.00


def test_receipt_total_with_large_numbers(toothbrush: Product) -> None:
    """Test receipt handles large quantities and totals"""
    receipt = Receipt()
    receipt.add_product(toothbrush, 100, 0.99, 99.00)

    assert receipt.total_price() == 99.00
