import json
import os
from typing import Any

from src.category import Category
from src.product import Product


def read_data(file_path: str | None = None) -> Any:
    """Вспомогательная функция, считывающая данные для создания объектов из JSON-файла"""
    if not file_path:
        dir_path = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(dir_path, "..", "data", "products.json")

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


def created_objects(data: list) -> list:
    """Вспомогательная функция, создающая объекты на основе данных, распакованных из JSON-файла"""
    categories = []
    for category in data:
        products = []
        for product in category["products"]:
            products.append(Product(**product))
        category["products"] = products
        categories.append(Category(**category))
    return categories


class ObjectsIterator:
    """Вспомогательный класс, позволяющий перебирать объекты других классов"""

    def __init__(self, category: Category) -> None:
        """метод инициализации итератора"""
        self.category = category
        self.index = 0

    def __iter__(self) -> "ObjectsIterator":
        """Создание итератора"""

        return self

    def __next__(self) -> str:
        """Метод перебора продуктов в выбранной категории, возвращает описание в формате str"""

        iterator = list(self.category.products.split("\n"))
        if self.index <= len(iterator) - 1:
            product = iterator[self.index]
            self.index += 1
            return product
        else:
            raise StopIteration


if __name__ == "__main__":  # pragma: no cover
    iterator = ObjectsIterator(created_objects(read_data())[0])
    for product in iterator:
        print(product)
