import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


@pytest.fixture
def first_product() -> Product:
    """Фикстура для инициализации объектов Product №1"""

    return Product("Стул", "Мебель для кухни", 3500, 3)


@pytest.fixture
def second_product() -> Product:
    """Фикстура для инициализации объекта класса Product №2"""

    return Product("Стол", "Мебель для офиса", 4000, 2)


@pytest.fixture
def first_category() -> Category:
    """Фикстура для инициализации объектов Category"""

    return Category(
        "Мебель",
        "Мебель для кухни, рабочих офисов",
        [Product("Стул", "Мебель для кухни", 3500, 3), Product("Стол", "Мебель для кухни", 7000, 5)],
    )


@pytest.fixture
def make_data() -> dict:
    """Фикстура для функции создания объектов классов"""

    return {
        "name": "Телевизоры",
        "description": "Современный телевизор",
        "products": [
            {"name": '55" QLED 4K', "description": "Фоновая подсветка", "price": 123000.0, "quantity": 7},
            {"name": "New horizonts", "description": "Лучшая цена", "price": 99999.99, "quantity": 1},
        ],
    }


@pytest.fixture
def make_data2() -> dict:
    """Фикстура для функции создания объектов классов"""

    return {
        "name": "Кофемашины",
        "description": "Комфорт для вас",
        "products": [
            {"name": "VITEK", "description": "Встроенный капучинатор", "price": 3000.0, "quantity": 2},
            {"name": "Polaris", "description": "Лучшая цена", "price": 5999.99, "quantity": 3},
        ],
    }


@pytest.fixture
def new_product_data() -> dict:
    """Фикстура-словарь для тестов с новым продуктом"""

    return {"name": "Стулик", "description": "Детская мебель", "price": 200, "quantity": 1}


@pytest.fixture
def first_smartphone() -> Smartphone:
    """Фикстура для инициализации объекта класса Smartphone"""

    return Smartphone(
        name="Nokia",
        description="Connecting people",
        price=99.99,
        quantity=1,
        efficiency=50.50,
        model="3310",
        memory=16,
        color="черный",
    )


@pytest.fixture
def second_smartphone() -> Smartphone:
    """Фикстура для инициализации объекта класса Smartphone"""

    return Smartphone("Iphone 15", "512GB, Gray space", 210000.0, 8, 98.2, "15", 512, "Gray space")


@pytest.fixture
def first_lawngrass() -> LawnGrass:
    """Фикстура для инициализации объекта класса LawnGrass"""

    return LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20, "Россия", "7 дней", "Зеленый")
