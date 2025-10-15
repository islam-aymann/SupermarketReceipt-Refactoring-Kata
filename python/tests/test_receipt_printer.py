from receipt_printer import ReceiptPrinter
from shopping_cart import ShoppingCart
from model_objects import SpecialOfferType, Product
from teller import Teller
from tests.fake_catalog import FakeCatalog


def test_create_receipt_printer_default_columns() -> None:
    """Test creating printer with default column width"""
    printer = ReceiptPrinter()

    assert printer.columns == 40


def test_create_receipt_printer_custom_columns() -> None:
    """Test creating printer with custom column width"""
    printer = ReceiptPrinter(columns=60)

    assert printer.columns == 60


def test_print_empty_receipt(catalog: FakeCatalog, teller: Teller) -> None:
    """Test printing an empty receipt"""
    cart = ShoppingCart()
    receipt = teller.checks_out_articles_from(cart)

    printer = ReceiptPrinter()
    output = printer.print_receipt(receipt)

    assert "Total:" in output
    assert "0.00" in output


def test_print_single_item_receipt(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test printing receipt with single item"""
    catalog.add_product(toothbrush, 0.99)

    cart = ShoppingCart()
    cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)
    printer = ReceiptPrinter()
    output = printer.print_receipt(receipt)

    assert "toothbrush" in output
    assert "0.99" in output
    assert "Total:" in output


def test_print_receipt_shows_quantity(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test that receipt shows quantity when > 1"""
    catalog.add_product(toothbrush, 0.99)

    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 3)

    receipt = teller.checks_out_articles_from(cart)
    printer = ReceiptPrinter()
    output = printer.print_receipt(receipt)

    assert "toothbrush" in output
    assert "0.99" in output
    assert "3" in output


def test_print_receipt_with_discount(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test printing receipt with discount"""
    catalog.add_product(toothbrush, 1.00)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    cart = ShoppingCart()
    for _ in range(3):
        cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)
    printer = ReceiptPrinter()
    output = printer.print_receipt(receipt)

    assert "3 for 2" in output
    assert "toothbrush" in output
    assert "2.00" in output


def test_print_receipt_with_kilo_product(
    catalog: FakeCatalog,
    teller: Teller,
    apples: Product,
) -> None:
    """Test printing KILO product shows 3 decimal places"""
    catalog.add_product(apples, 1.99)

    cart = ShoppingCart()
    cart.add_item_quantity(apples, 2.5)

    receipt = teller.checks_out_articles_from(cart)
    printer = ReceiptPrinter()
    output = printer.print_receipt(receipt)

    assert "apples" in output
    assert "2.500" in output


def test_print_receipt_formatting_alignment(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test that receipt has proper alignment"""
    catalog.add_product(toothbrush, 0.99)

    cart = ShoppingCart()
    cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)
    printer = ReceiptPrinter(columns=40)
    output = printer.print_receipt(receipt)

    lines = output.split("\n")
    for line in lines:
        if line.strip():
            assert len(line) <= 41


def test_print_multiple_items_and_discounts(
    catalog_with_products: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
    cola: Product,
) -> None:
    """Test printing complex receipt"""
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)
    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, cola, 10.0)

    cart = ShoppingCart()
    for _ in range(3):
        cart.add_item(toothbrush)
    cart.add_item(cola)

    receipt = teller.checks_out_articles_from(cart)
    printer = ReceiptPrinter()
    output = printer.print_receipt(receipt)

    assert "toothbrush" in output
    assert "cola" in output
    assert "3 for 2" in output
    assert "10.0% off" in output
    assert "Total:" in output


def test_print_price_format() -> None:
    """Test price formatting to 2 decimal places"""
    printer = ReceiptPrinter()

    assert printer.print_price(0.99) == "0.99"
    assert printer.print_price(1.0) == "1.00"
    assert printer.print_price(10.5) == "10.50"
    assert printer.print_price(99.999) == "100.00"
