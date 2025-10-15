import pytest
from model_objects import (
    Product,
    ProductQuantity,
    ProductUnit,
    SpecialOfferType,
    Offer,
    Discount,
)


def test_create_product_with_each_unit() -> None:
    """Test creating a product with EACH unit"""
    product = Product("toothbrush", ProductUnit.EACH)

    assert product.name == "toothbrush"
    assert product.unit == ProductUnit.EACH


def test_create_product_with_kilo_unit() -> None:
    """Test creating a product with KILO unit"""
    product = Product("apples", ProductUnit.KILO)

    assert product.name == "apples"
    assert product.unit == ProductUnit.KILO


def test_products_with_same_name_are_different_objects() -> None:
    """Test that two products with same name are different instances"""
    product1 = Product("toothbrush", ProductUnit.EACH)
    product2 = Product("toothbrush", ProductUnit.EACH)

    assert product1 is not product2
    assert product1.name == product2.name


def test_create_product_quantity(toothbrush: Product) -> None:
    """Test creating a ProductQuantity"""
    pq = ProductQuantity(toothbrush, 3)

    assert pq.product == toothbrush
    assert pq.quantity == 3


def test_product_quantity_with_fractional_amount(apples: Product) -> None:
    """Test ProductQuantity with fractional quantity"""
    pq = ProductQuantity(apples, 2.5)

    assert pq.product == apples
    assert pq.quantity == 2.5


def test_create_three_for_two_offer(toothbrush: Product) -> None:
    """Test creating a THREE_FOR_TWO offer"""
    offer = Offer(SpecialOfferType.THREE_FOR_TWO, toothbrush, None)

    assert offer.offer_type == SpecialOfferType.THREE_FOR_TWO
    assert offer.product == toothbrush
    assert offer.argument is None


def test_create_two_for_amount_offer(cola: Product) -> None:
    """Test creating a TWO_FOR_AMOUNT offer"""
    offer = Offer(SpecialOfferType.TWO_FOR_AMOUNT, cola, 2.50)

    assert offer.offer_type == SpecialOfferType.TWO_FOR_AMOUNT
    assert offer.product == cola
    assert offer.argument == 2.50


def test_create_percentage_discount_offer(toothbrush: Product) -> None:
    """Test creating a percentage discount offer"""
    offer = Offer(SpecialOfferType.TEN_PERCENT_DISCOUNT, toothbrush, 10.0)

    assert offer.offer_type == SpecialOfferType.TEN_PERCENT_DISCOUNT
    assert offer.argument == 10.0


def test_create_five_for_amount_offer(rice: Product) -> None:
    """Test creating a FIVE_FOR_AMOUNT offer"""
    offer = Offer(SpecialOfferType.FIVE_FOR_AMOUNT, rice, 7.50)

    assert offer.offer_type == SpecialOfferType.FIVE_FOR_AMOUNT
    assert offer.argument == 7.50


def test_create_discount(toothbrush: Product) -> None:
    """Test creating a Discount"""
    discount = Discount(toothbrush, "3 for 2", -0.99)

    assert discount.product == toothbrush
    assert discount.description == "3 for 2"
    assert discount.discount_amount == -0.99


def test_discount_amount_is_negative(cola: Product) -> None:
    """Test that discount amounts are negative"""
    discount = Discount(cola, "2 for 2.50", -0.50)

    assert discount.discount_amount < 0


def test_discount_with_percentage_description(toothbrush: Product) -> None:
    """Test discount with percentage description"""
    discount = Discount(toothbrush, "10.0% off", -0.099)

    assert "%" in discount.description
    assert discount.discount_amount == pytest.approx(-0.099, 0.001)


def test_product_unit_enum_values() -> None:
    """Test ProductUnit enum has correct values"""
    assert ProductUnit.EACH.value == 1
    assert ProductUnit.KILO.value == 2


def test_product_unit_comparison() -> None:
    """Test comparing ProductUnit values"""
    assert ProductUnit.EACH == ProductUnit.EACH
    assert ProductUnit.KILO == ProductUnit.KILO
    assert ProductUnit.EACH != ProductUnit.KILO


def test_special_offer_type_enum_values() -> None:
    """Test SpecialOfferType enum has all expected values"""
    assert SpecialOfferType.THREE_FOR_TWO.value == 1
    assert SpecialOfferType.TEN_PERCENT_DISCOUNT.value == 2
    assert SpecialOfferType.TWO_FOR_AMOUNT.value == 3
    assert SpecialOfferType.FIVE_FOR_AMOUNT.value == 4


def test_all_offer_types_exist() -> None:
    """Test that all offer types are defined"""
    offer_types = [
        SpecialOfferType.THREE_FOR_TWO,
        SpecialOfferType.TEN_PERCENT_DISCOUNT,
        SpecialOfferType.TWO_FOR_AMOUNT,
        SpecialOfferType.FIVE_FOR_AMOUNT,
    ]

    assert len(offer_types) == 4
