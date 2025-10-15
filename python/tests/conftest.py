import pytest
from model_objects import Product, ProductUnit
from tests.fake_catalog import FakeCatalog
from teller import Teller


@pytest.fixture
def catalog() -> FakeCatalog:
    """Provide a fresh FakeCatalog for each test"""
    return FakeCatalog()


@pytest.fixture
def teller(catalog: FakeCatalog) -> Teller:
    """Provide a Teller instance with the catalog"""
    return Teller(catalog)


@pytest.fixture
def toothbrush() -> Product:
    """Standard EACH product for testing"""
    return Product("toothbrush", ProductUnit.EACH)


@pytest.fixture
def apples() -> Product:
    """Standard KILO product for testing"""
    return Product("apples", ProductUnit.KILO)


@pytest.fixture
def cola() -> Product:
    """Another EACH product for testing"""
    return Product("cola", ProductUnit.EACH)


@pytest.fixture
def rice() -> Product:
    """Product for FIVE_FOR_AMOUNT testing"""
    return Product("rice", ProductUnit.EACH)


@pytest.fixture
def bread() -> Product:
    """Additional product for multi-product tests"""
    return Product("bread", ProductUnit.EACH)


@pytest.fixture
def catalog_with_products(
    catalog: FakeCatalog,
    toothbrush: Product,
    apples: Product,
    cola: Product,
    rice: Product,
) -> FakeCatalog:
    """Catalog pre-populated with standard products"""
    catalog.add_product(toothbrush, 0.99)
    catalog.add_product(apples, 1.99)
    catalog.add_product(cola, 1.50)
    catalog.add_product(rice, 2.00)
    return catalog
