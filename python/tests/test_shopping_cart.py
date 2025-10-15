from shopping_cart import ShoppingCart
from model_objects import Product


def test_create_empty_cart() -> None:
    """Test creating an empty shopping cart"""
    cart = ShoppingCart()

    assert len(cart.items) == 0
    assert len(cart.product_quantities) == 0


def test_add_single_item(toothbrush: Product) -> None:
    """Test adding a single item to cart"""
    cart = ShoppingCart()
    cart.add_item(toothbrush)

    assert len(cart.items) == 1
    assert cart.product_quantities[toothbrush] == 1.0


def test_add_item_with_quantity(apples: Product) -> None:
    """Test adding item with specific quantity"""
    cart = ShoppingCart()
    cart.add_item_quantity(apples, 2.5)

    assert len(cart.items) == 1
    assert cart.product_quantities[apples] == 2.5


def test_add_same_item_multiple_times(toothbrush: Product) -> None:
    """Test adding same item multiple times accumulates quantity"""
    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item(toothbrush)
    cart.add_item(toothbrush)

    assert len(cart.items) == 3
    assert cart.product_quantities[toothbrush] == 3.0


def test_add_item_quantity_multiple_times(apples: Product) -> None:
    """Test adding item quantity multiple times accumulates"""
    cart = ShoppingCart()
    cart.add_item_quantity(apples, 1.5)
    cart.add_item_quantity(apples, 2.0)

    assert cart.product_quantities[apples] == 3.5


def test_add_different_products(
    toothbrush: Product,
    apples: Product,
    cola: Product,
) -> None:
    """Test adding multiple different products"""
    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item_quantity(apples, 2.5)
    cart.add_item(cola)

    assert len(cart.product_quantities) == 3
    assert cart.product_quantities[toothbrush] == 1.0
    assert cart.product_quantities[apples] == 2.5
    assert cart.product_quantities[cola] == 1.0


def test_items_list_contains_all_additions(toothbrush: Product) -> None:
    """Test that items list contains every add operation"""
    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item(toothbrush)

    assert len(cart.items) == 2
    assert all(item.product == toothbrush for item in cart.items)


def test_product_quantities_dict_structure(toothbrush: Product, cola: Product) -> None:
    """Test product_quantities is a proper dictionary"""
    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item(cola)

    assert isinstance(cart.product_quantities, dict)
    assert toothbrush in cart.product_quantities.keys()
    assert cola in cart.product_quantities.keys()


def test_add_zero_quantity(toothbrush: Product) -> None:
    """Test adding item with zero quantity"""
    cart = ShoppingCart()
    cart.add_item_quantity(toothbrush, 0)

    assert cart.product_quantities[toothbrush] == 0


def test_mixed_add_methods_same_product(toothbrush: Product) -> None:
    """Test using both add_item and add_item_quantity on same product"""
    cart = ShoppingCart()
    cart.add_item(toothbrush)
    cart.add_item_quantity(toothbrush, 2.0)

    assert cart.product_quantities[toothbrush] == 3.0
