import pytest
from model_objects import Product, SpecialOfferType, ProductUnit
from shopping_cart import ShoppingCart
from teller import Teller
from tests.fake_catalog import FakeCatalog


def test_ten_percent_discount() -> None:
    """verifies no discount applied when product doesn't have offer"""
    catalog = FakeCatalog()
    toothbrush = Product("toothbrush", ProductUnit.EACH)
    catalog.add_product(toothbrush, 0.99)

    apples = Product("apples", ProductUnit.KILO)
    catalog.add_product(apples, 1.99)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, toothbrush, 10.0)

    cart = ShoppingCart()
    cart.add_item_quantity(apples, 2.5)

    receipt = teller.checks_out_articles_from(cart)

    assert 4.975 == pytest.approx(receipt.total_price(), 0.01)
    assert [] == receipt.discounts
    assert 1 == len(receipt.items)
    receipt_item = receipt.items[0]
    assert apples == receipt_item.product
    assert 1.99 == receipt_item.price
    assert 2.5 * 1.99 == pytest.approx(receipt_item.total_price, 0.01)
    assert 2.5 == receipt_item.quantity


def test_complete_shopping_scenario_with_multiple_offers() -> None:
    """Test realistic shopping scenario with multiple products and offers"""
    catalog = FakeCatalog()

    toothbrush = Product("toothbrush", ProductUnit.EACH)
    apples = Product("apples", ProductUnit.KILO)
    cola = Product("cola", ProductUnit.EACH)
    rice = Product("rice", ProductUnit.EACH)

    catalog.add_product(toothbrush, 0.99)
    catalog.add_product(apples, 1.99)
    catalog.add_product(cola, 1.50)
    catalog.add_product(rice, 2.00)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)
    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, apples, 10.0)
    teller.add_special_offer(SpecialOfferType.TWO_FOR_AMOUNT, cola, 2.50)
    teller.add_special_offer(SpecialOfferType.FIVE_FOR_AMOUNT, rice, 7.50)

    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 3)
    cart.add_item_quantity(apples, 2.5)
    cart.add_item_quantity(cola, 2)
    cart.add_item_quantity(rice, 5)

    receipt = teller.checks_out_articles_from(cart)

    expected_total = 16.4575
    assert expected_total == pytest.approx(receipt.total_price(), 0.01)
    assert 4 == len(receipt.items)
    assert 4 == len(receipt.discounts)


def test_mixed_offer_and_non_offer_products() -> None:
    """Test cart with some products having offers and others not"""
    catalog = FakeCatalog()

    toothbrush = Product("toothbrush", ProductUnit.EACH)
    bread = Product("bread", ProductUnit.EACH)
    milk = Product("milk", ProductUnit.EACH)

    catalog.add_product(toothbrush, 0.99)
    catalog.add_product(bread, 1.50)
    catalog.add_product(milk, 2.00)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 3)
    cart.add_item(bread)
    cart.add_item(milk)

    receipt = teller.checks_out_articles_from(cart)

    assert 5.48 == pytest.approx(receipt.total_price(), 0.01)
    assert 1 == len(receipt.discounts)


def test_customer_buys_one_of_everything_no_discounts() -> None:
    """Test scenario where customer buys one of each product (no discounts apply)"""
    catalog = FakeCatalog()

    products = [
        Product("toothbrush", ProductUnit.EACH),
        Product("cola", ProductUnit.EACH),
        Product("rice", ProductUnit.EACH),
    ]

    prices = [0.99, 1.50, 2.00]

    for product, price in zip(products, prices):
        catalog.add_product(product, price)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, products[0], None)
    teller.add_special_offer(SpecialOfferType.TWO_FOR_AMOUNT, products[1], 2.50)
    teller.add_special_offer(SpecialOfferType.FIVE_FOR_AMOUNT, products[2], 7.50)

    cart = ShoppingCart()
    for product in products:
        cart.add_item(product)

    receipt = teller.checks_out_articles_from(cart)

    expected_total = sum(prices)
    assert expected_total == pytest.approx(receipt.total_price(), 0.01)
    assert 0 == len(receipt.discounts)


def test_bulk_purchase_scenario() -> None:
    """Test large quantity purchase with multiple discount applications"""
    catalog = FakeCatalog()

    toothbrush = Product("toothbrush", ProductUnit.EACH)
    catalog.add_product(toothbrush, 1.00)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 10)

    receipt = teller.checks_out_articles_from(cart)

    assert 7.00 == pytest.approx(receipt.total_price(), 0.01)
    assert 1 == len(receipt.discounts)
    assert -3.00 == pytest.approx(receipt.discounts[0].discount_amount, 0.01)


def test_fractional_quantities_with_percentage_discount() -> None:
    """Test KILO products with fractional quantities and percentage discounts"""
    catalog = FakeCatalog()

    apples = Product("apples", ProductUnit.KILO)
    bananas = Product("bananas", ProductUnit.KILO)

    catalog.add_product(apples, 1.99)
    catalog.add_product(bananas, 1.50)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, apples, 15.0)
    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, bananas, 20.0)

    cart = ShoppingCart()
    cart.add_item_quantity(apples, 2.3)
    cart.add_item_quantity(bananas, 1.75)

    receipt = teller.checks_out_articles_from(cart)

    expected_total = (2.3 * 1.99 * 0.85) + (1.75 * 1.50 * 0.80)
    assert expected_total == pytest.approx(receipt.total_price(), 0.01)
    assert 2 == len(receipt.discounts)


def test_empty_cart_checkout() -> None:
    """Test checking out an empty cart"""
    catalog = FakeCatalog()
    teller = Teller(catalog)

    cart = ShoppingCart()
    receipt = teller.checks_out_articles_from(cart)

    assert 0.0 == receipt.total_price()
    assert 0 == len(receipt.items)
    assert 0 == len(receipt.discounts)


def test_same_product_added_incrementally() -> None:
    """Test adding same product multiple times using both methods"""
    catalog = FakeCatalog()

    cola = Product("cola", ProductUnit.EACH)
    catalog.add_product(cola, 1.50)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.TWO_FOR_AMOUNT, cola, 2.50)

    cart = ShoppingCart()
    cart.add_item(cola)
    cart.add_item(cola)

    receipt = teller.checks_out_articles_from(cart)

    assert 2.50 == pytest.approx(receipt.total_price(), 0.01)
    assert 1 == len(receipt.discounts)


def test_offer_barely_misses_threshold() -> None:
    """Test when quantity is just below offer threshold"""
    catalog = FakeCatalog()

    rice = Product("rice", ProductUnit.EACH)
    catalog.add_product(rice, 2.00)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.FIVE_FOR_AMOUNT, rice, 7.50)

    cart = ShoppingCart()
    cart.add_item_quantity(rice, 4)

    receipt = teller.checks_out_articles_from(cart)

    assert 8.00 == pytest.approx(receipt.total_price(), 0.01)
    assert 0 == len(receipt.discounts)


def test_offer_exactly_meets_threshold() -> None:
    """Test when quantity exactly meets offer threshold"""
    catalog = FakeCatalog()

    rice = Product("rice", ProductUnit.EACH)
    catalog.add_product(rice, 2.00)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.FIVE_FOR_AMOUNT, rice, 7.50)

    cart = ShoppingCart()
    cart.add_item_quantity(rice, 5)

    receipt = teller.checks_out_articles_from(cart)

    assert 7.50 == pytest.approx(receipt.total_price(), 0.01)
    assert 1 == len(receipt.discounts)


def test_percentage_discount_with_large_quantity() -> None:
    """Test percentage discount with large quantities"""
    catalog = FakeCatalog()

    toothbrush = Product("toothbrush", ProductUnit.EACH)
    catalog.add_product(toothbrush, 0.99)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, toothbrush, 25.0)

    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 20)

    receipt = teller.checks_out_articles_from(cart)

    expected_total = 20 * 0.99 * 0.75
    assert expected_total == pytest.approx(receipt.total_price(), 0.01)
    assert 1 == len(receipt.discounts)
    assert -4.95 == pytest.approx(receipt.discounts[0].discount_amount, 0.01)


def test_zero_price_product() -> None:
    """Test product with zero price (free sample)"""
    catalog = FakeCatalog()

    sample = Product("sample", ProductUnit.EACH)
    catalog.add_product(sample, 0.00)

    teller = Teller(catalog)
    cart = ShoppingCart()
    cart.add_item(sample)

    receipt = teller.checks_out_articles_from(cart)

    assert 0.00 == receipt.total_price()


def test_very_small_price() -> None:
    """Test product with very small price"""
    catalog = FakeCatalog()

    candy = Product("candy", ProductUnit.EACH)
    catalog.add_product(candy, 0.01)

    teller = Teller(catalog)
    cart = ShoppingCart()
    cart.add_item(candy)

    receipt = teller.checks_out_articles_from(cart)

    assert 0.01 == pytest.approx(receipt.total_price(), 0.001)


def test_very_large_price() -> None:
    """Test product with very large price"""
    catalog = FakeCatalog()

    tv = Product("television", ProductUnit.EACH)
    catalog.add_product(tv, 999.99)

    teller = Teller(catalog)
    cart = ShoppingCart()
    cart.add_item(tv)

    receipt = teller.checks_out_articles_from(cart)

    assert 999.99 == pytest.approx(receipt.total_price(), 0.01)


def test_very_small_fractional_quantity() -> None:
    """Test very small fractional quantity"""
    catalog = FakeCatalog()

    spice = Product("saffron", ProductUnit.KILO)
    catalog.add_product(spice, 100.00)

    teller = Teller(catalog)
    cart = ShoppingCart()
    cart.add_item_quantity(spice, 0.001)

    receipt = teller.checks_out_articles_from(cart)

    assert 0.10 == pytest.approx(receipt.total_price(), 0.01)


def test_multiple_calls_to_add_item_quantity_accumulate() -> None:
    """Regression: Verify quantities accumulate correctly"""
    catalog = FakeCatalog()

    cola = Product("cola", ProductUnit.EACH)
    catalog.add_product(cola, 1.50)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.TWO_FOR_AMOUNT, cola, 2.50)

    cart = ShoppingCart()
    cart.add_item_quantity(cola, 1)
    cart.add_item_quantity(cola, 1)

    receipt = teller.checks_out_articles_from(cart)

    assert 2.50 == pytest.approx(receipt.total_price(), 0.01)


def test_discount_description_format_is_correct() -> None:
    """Regression: Verify discount descriptions match expected format"""
    catalog = FakeCatalog()

    toothbrush = Product("toothbrush", ProductUnit.EACH)
    catalog.add_product(toothbrush, 1.00)

    teller = Teller(catalog)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 3)

    receipt = teller.checks_out_articles_from(cart)

    assert receipt.discounts[0].description == "3 for 2"
    assert receipt.discounts[0].product == toothbrush
