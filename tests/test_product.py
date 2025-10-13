import pytest

from src.product import Product


def test_product_init(first_product: Product) -> None:
    """Тест функции инициализации объекта Product"""

    assert first_product.name == "Стул"
    assert first_product.description == "Мебель для кухни"
    assert first_product.price == 3500
    assert first_product.quantity == 3


def test_product_new_product(new_product_data: dict) -> None:
    """Тест для метода создания нового экзмепляра класса Product из данных словаря"""

    new_product = Product.new_product(new_product_data)
    assert new_product.name == "Стулик"
    assert new_product.description == "Детская мебель"
    assert new_product.price == 200
    assert new_product.quantity == 1


@pytest.mark.parametrize(
    "new_price, expected, out",
    [
        (100.00, 100.00, ""),
        (0.00, 3500, "Цена не должна быть нулевая или отрицательная\n"),
        (-10.00, 3500, "Цена не должна быть нулевая или отрицательная\n"),
    ],
)
def test_product_price_setter(
    first_product: Product, new_price: float | int, expected: float | int, out: str, capsys: pytest.CaptureFixture[str]
) -> None:
    """Тест для сеттера изменения значения атрибута __price"""

    first_product.price = new_price
    capture = capsys.readouterr()
    assert first_product.price == expected
    assert capture.out == out


def test_product_str(first_product: Product, second_product: Product) -> None:
    """Тест для метода __str__ в классе Product"""

    assert str(first_product) == "Стул, 3500 руб. Остаток: 3 шт."
    assert str(second_product) == "Стол, 4000 руб. Остаток: 2 шт."


def test_product_add(first_product: Product, second_product: Product) -> None:
    """Тест для метода __add__ в классе Product"""

    result = first_product + second_product
    assert result == 18500
