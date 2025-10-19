import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


def test_category_init(first_category: Category) -> None:
    """Тест функции инициализации объекта Category"""

    assert first_category.name == "Мебель"
    assert first_category.description == "Мебель для кухни, рабочих офисов"
    assert first_category.products == "Стул, 3500 руб. Остаток: 3 шт.\nСтол, 7000 руб. Остаток: 5 шт.\n"

    # Подсчет количества категорий и товаров
    assert first_category.category_count == 1
    assert first_category.product_count == 2


def test_category_products_property(first_category: Category) -> None:
    """Тест для геттера атрибута __products"""

    assert first_category.products == "Стул, 3500 руб. Остаток: 3 шт.\nСтол, 7000 руб. Остаток: 5 шт.\n"


def test_category_add_product(first_category: Category, new_product_data: dict) -> None:
    """Тест для метода добавления новых продуктов в __products"""

    Category.product_count = len(list(first_category.products.split("\n"))) - 1
    new_product = Product.new_product(new_product_data)
    first_category.add_product(new_product)
    assert "Стул, 3500 руб. Остаток: 3 шт." in first_category.products
    assert first_category.product_count == 3


def test_category_str(first_category: Category) -> None:
    """Тест для метода __str__ в классе Category"""

    assert str(first_category) == "Мебель, количество продуктов: 8 шт."


def test_category_add_product2(
    first_category: Category, first_smartphone: Smartphone, first_lawngrass: LawnGrass, alien: str = "tetris"
) -> None:
    """Тест для метода добавления новых продуктов в __products - разные подклассы Product, TypeErrorgit"""
    Category.product_count = len(list(first_category.products.split("\n"))) - 1
    first_category.add_product(first_smartphone)
    first_category.add_product(first_lawngrass)

    assert "Nokia, 99.99 руб. Остаток: 1 шт." in first_category.products
    assert "Газонная трава, 500.0 руб. Остаток: 20 шт." in first_category.products

    with pytest.raises(TypeError):
        first_category.add_product(alien)

    assert first_category.product_count == 4


def test_middle_price1(first_category: Category) -> None:
    """Тест для подсчета средней цены товаров в категории - норма"""

    assert first_category.middle_price() == 5250.0


def test_middle_price2() -> None:
    """Тест для подсчета средней цены товаров в категории - пустая категория"""

    category_empty = Category("Пустая категория", "Категория без продуктов", [])
    assert category_empty.middle_price() == 0
