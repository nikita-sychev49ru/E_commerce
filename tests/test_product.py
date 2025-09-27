from src.product import Product


def test_product_init(first_product: Product) -> None:
    """Тест функции инициализации объекта Product"""

    assert first_product.name == "Стул"
    assert first_product.description == "Мебель для кухни"
    assert first_product.price == 3500
    assert first_product.quantity == 3
