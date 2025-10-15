import pytest
from shopping_cart import ShoppingCart
from model_objects import SpecialOfferType, Product
from teller import Teller
from tests.fake_catalog import FakeCatalog


@pytest.mark.parametrize(
    "quantity,expected_total,expected_discount,description",
    [
        (1, 0.99, 0, "No discount with 1 item"),
        (2, 1.98, 0, "No discount with 2 items"),
        (3, 1.98, -0.99, "One free with 3 items"),
        (4, 2.97, -0.99, "One free with 4 items, one remainder"),
        (5, 3.96, -0.99, "One free with 5 items, two remainder"),
        (6, 3.96, -1.98, "Two free with 6 items"),
        (7, 4.95, -1.98, "Two free with 7 items, one remainder"),
        (9, 5.94, -2.97, "Three free with 9 items"),
    ],
)
def test_three_for_two_various_quantities(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
    quantity: int,
    expected_total: float,
    expected_discount: float,
    description: str,
) -> None:
    """Test THREE_FOR_TWO with various quantities"""
    catalog.add_product(toothbrush, 0.99)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    cart = ShoppingCart()
    for _ in range(quantity):
        cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)

    assert expected_total == pytest.approx(receipt.total_price(), 0.01), description

    if expected_discount == 0:
        assert 0 == len(receipt.discounts), f"Should have no discounts: {description}"
    else:
        assert 1 == len(receipt.discounts), f"Should have 1 discount: {description}"
        assert expected_discount == pytest.approx(
            receipt.discounts[0].discount_amount, 0.01
        ), description
        assert "3 for 2" == receipt.discounts[0].description


@pytest.mark.parametrize(
    "quantity,special_price,expected_total,expected_discount,description",
    [
        (1, 2.50, 1.50, 0, "No discount with 1 item"),
        (2, 2.50, 2.50, -0.50, "Special price for 2 items"),
        (3, 2.50, 4.00, -0.50, "Special price for 2 items, 1 at full price"),
        (4, 2.50, 5.00, -1.00, "Special price for 4 items (2 pairs)"),
        (5, 2.50, 6.50, -1.00, "Special price for 4 items, 1 at full price"),
        (2, 2.00, 2.00, -1.00, "Better special price (2 for $2)"),
    ],
)
def test_two_for_amount_various_scenarios(
    catalog: FakeCatalog,
    teller: Teller,
    cola: Product,
    quantity: int,
    special_price: float,
    expected_total: float,
    expected_discount: float,
    description: str,
) -> None:
    """Test TWO_FOR_AMOUNT with various scenarios"""
    catalog.add_product(cola, 1.50)
    teller.add_special_offer(SpecialOfferType.TWO_FOR_AMOUNT, cola, special_price)

    cart = ShoppingCart()
    for _ in range(quantity):
        cart.add_item(cola)

    receipt = teller.checks_out_articles_from(cart)

    assert expected_total == pytest.approx(receipt.total_price(), 0.01), description

    if expected_discount == 0:
        assert 0 == len(receipt.discounts), f"Should have no discounts: {description}"
    else:
        assert 1 == len(receipt.discounts), f"Should have 1 discount: {description}"
        assert expected_discount == pytest.approx(
            receipt.discounts[0].discount_amount, 0.01
        ), description


@pytest.mark.parametrize(
    "quantity,special_price,expected_total,expected_discount,description",
    [
        (1, 7.50, 2.00, 0, "No discount with 1 item"),
        (4, 7.50, 8.00, 0, "No discount with 4 items"),
        (5, 7.50, 7.50, -2.50, "Special price for 5 items"),
        (6, 7.50, 9.50, -2.50, "Special price for 5, 1 at full price"),
        (10, 7.50, 15.00, -5.00, "Special price for 10 items (2 groups)"),
        (12, 7.50, 19.00, -5.00, "Special price for 10, 2 at full price"),
    ],
)
def test_five_for_amount_various_scenarios(
    catalog: FakeCatalog,
    teller: Teller,
    rice: Product,
    quantity: int,
    special_price: float,
    expected_total: float,
    expected_discount: float,
    description: str,
) -> None:
    """Test FIVE_FOR_AMOUNT with various scenarios"""
    catalog.add_product(rice, 2.00)
    teller.add_special_offer(SpecialOfferType.FIVE_FOR_AMOUNT, rice, special_price)

    cart = ShoppingCart()
    for _ in range(quantity):
        cart.add_item(rice)

    receipt = teller.checks_out_articles_from(cart)

    assert expected_total == pytest.approx(receipt.total_price(), 0.01), description

    if expected_discount == 0:
        assert 0 == len(receipt.discounts), f"Should have no discounts: {description}"
    else:
        assert 1 == len(receipt.discounts), f"Should have 1 discount: {description}"
        assert expected_discount == pytest.approx(
            receipt.discounts[0].discount_amount, 0.01
        ), description


@pytest.mark.parametrize(
    "quantity,unit_price,discount_percent,expected_total,expected_discount",
    [
        (1, 0.99, 10.0, 0.891, -0.099),
        (2, 0.99, 10.0, 1.782, -0.198),
        (5, 0.99, 10.0, 4.455, -0.495),
        (1, 2.00, 15.0, 1.70, -0.30),
        (3, 2.00, 15.0, 5.10, -0.90),
        (2, 1.50, 20.0, 2.40, -0.60),
    ],
)
def test_percentage_discount_various_scenarios(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
    quantity: int,
    unit_price: float,
    discount_percent: float,
    expected_total: float,
    expected_discount: float,
) -> None:
    """Test percentage discount with various scenarios"""
    catalog.add_product(toothbrush, unit_price)
    teller.add_special_offer(
        SpecialOfferType.TEN_PERCENT_DISCOUNT, toothbrush, discount_percent
    )

    cart = ShoppingCart()
    for _ in range(quantity):
        cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)

    assert expected_total == pytest.approx(receipt.total_price(), 0.01)
    assert 1 == len(receipt.discounts)
    assert expected_discount == pytest.approx(
        receipt.discounts[0].discount_amount, 0.01
    )


def test_percentage_discount_with_fractional_quantity(
    catalog: FakeCatalog,
    teller: Teller,
    apples: Product,
) -> None:
    """Test percentage discount with KILO product"""
    catalog.add_product(apples, 1.99)
    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, apples, 10.0)

    cart = ShoppingCart()
    cart.add_item_quantity(apples, 2.5)

    receipt = teller.checks_out_articles_from(cart)

    expected_total = 2.5 * 1.99 * 0.9
    assert expected_total == pytest.approx(receipt.total_price(), 0.01)


def test_multiple_products_with_different_offers(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
    cola: Product,
) -> None:
    """Test cart with multiple products having different offers"""
    catalog.add_product(toothbrush, 0.99)
    catalog.add_product(cola, 1.50)

    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)
    teller.add_special_offer(SpecialOfferType.TWO_FOR_AMOUNT, cola, 2.50)

    cart = ShoppingCart()
    for _ in range(3):
        cart.add_item(toothbrush)
    for _ in range(2):
        cart.add_item(cola)

    receipt = teller.checks_out_articles_from(cart)

    assert 4.48 == pytest.approx(receipt.total_price(), 0.01)
    assert 2 == len(receipt.discounts)


def test_product_with_offer_and_without_offer(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
    apples: Product,
) -> None:
    """Test mixing products with and without offers"""
    catalog.add_product(toothbrush, 0.99)
    catalog.add_product(apples, 1.99)

    teller.add_special_offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, toothbrush, 10.0)

    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item_quantity(apples, 2.0)

    receipt = teller.checks_out_articles_from(cart)

    assert 4.871 == pytest.approx(receipt.total_price(), 0.01)
    assert 1 == len(receipt.discounts)


def test_no_offer_applies_below_threshold(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test that offers don't apply when quantity below threshold"""
    catalog.add_product(toothbrush, 1.00)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)

    assert 2.00 == pytest.approx(receipt.total_price(), 0.01)
    assert 0 == len(receipt.discounts)
