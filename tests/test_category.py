from src.category import Category
from src.product import Product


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
