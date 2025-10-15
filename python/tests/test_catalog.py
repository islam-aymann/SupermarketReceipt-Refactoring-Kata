from model_objects import Product
from tests.fake_catalog import FakeCatalog

import pytest
from catalog import SupermarketCatalog


def test_add_product(catalog: FakeCatalog, toothbrush: Product) -> None:
    """Test adding a product to the catalog"""
    catalog.add_product(toothbrush, 0.99)

    assert toothbrush.name in catalog.products
    assert catalog.products[toothbrush.name] == toothbrush
    assert catalog.prices[toothbrush.name] == 0.99


def test_unit_price_returns_correct_price(
    catalog: FakeCatalog,
    toothbrush: Product,
) -> None:
    """Test retrieving unit price for a product"""
    catalog.add_product(toothbrush, 0.99)

    assert catalog.unit_price(toothbrush) == 0.99


def test_add_multiple_products(
    catalog: FakeCatalog,
    toothbrush: Product,
    apples: Product,
) -> None:
    """Test adding multiple products to catalog"""
    catalog.add_product(toothbrush, 0.99)
    catalog.add_product(apples, 1.99)

    assert len(catalog.products) == 2
    assert catalog.unit_price(toothbrush) == 0.99
    assert catalog.unit_price(apples) == 1.99


def test_update_product_price(catalog: FakeCatalog, toothbrush: Product) -> None:
    """Test updating the price of an existing product"""
    catalog.add_product(toothbrush, 0.99)
    catalog.add_product(toothbrush, 1.49)

    assert catalog.unit_price(toothbrush) == 1.49


def test_catalog_with_zero_price(catalog: FakeCatalog, toothbrush: Product) -> None:
    """Test adding product with zero price (free item)"""
    catalog.add_product(toothbrush, 0.00)

    assert catalog.unit_price(toothbrush) == 0.00


def test_catalog_with_high_precision_price(
    catalog: FakeCatalog,
    toothbrush: Product,
) -> None:
    """Test product with high precision price"""
    catalog.add_product(toothbrush, 1.999)

    assert catalog.unit_price(toothbrush) == 1.999


def test_actual_catalog_require_initialization(bread: Product):
    """Test actual SupermarketCatalog methods"""
    catalog = SupermarketCatalog()

    with pytest.raises(Exception):
        catalog.unit_price(bread)

    with pytest.raises(Exception):
        catalog.add_product(bread, 0.01)
