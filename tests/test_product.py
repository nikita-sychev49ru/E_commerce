import pytest

from src.product import LawnGrass, Product, Smartphone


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
        first_product: Product, new_price: float | int, expected: float | int, out: str,
        capsys: pytest.CaptureFixture[str]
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


def test_product_add1(first_product: Product, second_product: Product) -> None:
    """Тест для метода __add__ в классе Product"""

    result = first_product + second_product
    assert result == 18500


def test_smartphone_init(first_smartphone: Smartphone) -> None:
    """тест инициализатора для класса Smartphone"""

    assert isinstance(first_smartphone, Smartphone)
    assert first_smartphone.name == "Nokia"
    assert first_smartphone.price == 99.99
    assert first_smartphone.model == "3310"
    assert issubclass(type(first_smartphone), Product)
    assert str(first_smartphone) == "Nokia, 99.99 руб. Остаток: 1 шт."


def test_lawngrass_init(first_lawngrass: LawnGrass) -> None:
    """тест инициализатора для класса LawnGrass"""

    assert isinstance(first_lawngrass, LawnGrass)
    assert first_lawngrass.name == "Газонная трава"
    assert first_lawngrass.germination_period == "7 дней"
    assert first_lawngrass.price == 500.0
    assert issubclass(type(first_lawngrass), Product)
    assert str(first_lawngrass) == "Газонная трава, 500.0 руб. Остаток: 20 шт."


def test_product_add2(first_smartphone: Smartphone, second_smartphone: Smartphone) -> None:
    """Тест для метода __add__ в подклассе Product - Smartphone"""

    assert first_smartphone + second_smartphone == 1680099.99


def test_product_add3(first_smartphone: Smartphone, first_lawngrass: LawnGrass) -> None:
    """Тест для метода __add__ в подклассе Product - ошибка, данные разных типов"""

    with pytest.raises(TypeError):
        first_smartphone + first_lawngrass


def test_product_zero_quantity(capsys: pytest.CaptureFixture[str]) -> None:
    """Тест на определение нулевого количества товара"""

    with pytest.raises(ValueError):
        captured = capsys.readouterr()
        Product("Polaris", "Лучшая цена", 5999.99, 0)
        assert "Товар с нулевым количеством не может быть добавлен\n" in captured


def test_smartphone_zero_quantity() -> None:
    """Тест смартфона на определение нулевого количества"""

    with pytest.raises(ValueError):
        Smartphone("Iphone 15", "512", 210000.0, 0, 98.2, "15", 512, "Gray")


def test_lawngrass_zero_quantity() -> None:
    """Тест газонной травы на определение нулевого количества"""

    with pytest.raises(ValueError):
        LawnGrass("Газонная трава", "Для газона", 500.0, 0, "Россия", "7 дней", "Зеленый")
