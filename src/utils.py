import json
import os
from typing import Any

from src.category import Category
from src.product import Product


def read_data(file_path: str | None = None) -> Any:
    """Вспомогательная функция, которая считывает данные для создания объектов из JSON-файла"""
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
