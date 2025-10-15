import pytest
from teller import Teller
from shopping_cart import ShoppingCart
from model_objects import SpecialOfferType, Product
from tests.fake_catalog import FakeCatalog


def test_create_teller_with_catalog(catalog: FakeCatalog) -> None:
    """Test creating a teller with a catalog"""
    teller = Teller(catalog)

    assert teller.catalog == catalog
    assert len(teller.offers) == 0


def test_add_special_offer(teller: Teller, toothbrush: Product) -> None:
    """Test adding a special offer"""
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    assert toothbrush in teller.offers
    assert teller.offers[toothbrush].offer_type == SpecialOfferType.THREE_FOR_TWO


def test_add_multiple_offers_different_products(
    teller: Teller,
    toothbrush: Product,
    cola: Product,
) -> None:
    """Test adding offers for different products"""
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)
    teller.add_special_offer(SpecialOfferType.TWO_FOR_AMOUNT, cola, 2.50)

    assert len(teller.offers) == 2
    assert toothbrush in teller.offers
    assert cola in teller.offers


def test_checkout_empty_cart(catalog: FakeCatalog, teller: Teller) -> None:
    """Test checking out an empty cart"""
    cart = ShoppingCart()
    receipt = teller.checks_out_articles_from(cart)

    assert len(receipt.items) == 0
    assert receipt.total_price() == 0.0


def test_checkout_single_item_no_offer(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test checking out single item without any offer"""
    catalog.add_product(toothbrush, 0.99)

    cart = ShoppingCart()
    cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)

    assert len(receipt.items) == 1
    assert receipt.total_price() == pytest.approx(0.99, 0.01)
    assert len(receipt.discounts) == 0


def test_checkout_multiple_items_no_offer(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test checking out multiple items without offer"""
    catalog.add_product(toothbrush, 0.99)

    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)

    assert receipt.total_price() == pytest.approx(1.98, 0.01)
    assert len(receipt.discounts) == 0


def test_checkout_with_offer_applied(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test checkout with offer applied"""
    catalog.add_product(toothbrush, 1.00)
    teller.add_special_offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item(toothbrush)
    cart.add_item(toothbrush)

    receipt = teller.checks_out_articles_from(cart)

    assert receipt.total_price() == pytest.approx(2.00, 0.01)
    assert len(receipt.discounts) == 1


def test_receipt_item_details_correct(
    catalog: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
) -> None:
    """Test that receipt items have correct details"""
    catalog.add_product(toothbrush, 0.99)

    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 3)

    receipt = teller.checks_out_articles_from(cart)

    assert len(receipt.items) == 1
    item = receipt.items[0]
    assert item.product == toothbrush
    assert item.quantity == 3
    assert item.price == 0.99
    assert item.total_price == pytest.approx(2.97, 0.01)


def test_checkout_multiple_products(
    catalog_with_products: FakeCatalog,
    teller: Teller,
    toothbrush: Product,
    apples: Product,
) -> None:
    """Test checkout with multiple different products"""
    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item_quantity(apples, 2.0)

    receipt = teller.checks_out_articles_from(cart)

    assert receipt.total_price() == pytest.approx(4.97, 0.01)
    assert len(receipt.items) == 2
