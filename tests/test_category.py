from src.category import Category


def test_category_init(first_category: Category) -> None:
    """Тест функции инициализации объекта Category"""

    assert first_category.name == "Мебель"
    assert first_category.description == "Мебель для кухни, рабочих офисов"
    assert first_category.products[0].name == "Стул"
    assert first_category.products[0].description == "Мебель для кухни"
    assert first_category.products[0].price == 3500
    assert first_category.products[0].quantity == 3

    # Подсчет количества категорий и товаров
    assert first_category.category_count == 1
    assert first_category.product_count == 2
