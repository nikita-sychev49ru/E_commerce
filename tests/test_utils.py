import json
import os
from json import JSONDecodeError
from unittest.mock import mock_open, patch

import pytest

from src.category import Category
from src.utils import ObjectsIterator, created_objects, read_data



def test_read_data1(make_data: dict) -> None:
    """Тест для функции чтения данных из JSON - норма"""

    with patch("builtins.open", mock_open(read_data=json.dumps(make_data))):
        result = read_data(mock_open())
        assert result == {
            "description": "Современный телевизор",
            "name": "Телевизоры",
            "products": [
                {"description": "Фоновая подсветка", "name": '55" QLED 4K', "price": 123000.0, "quantity": 7},
                {"name": "New horizonts", "description": "Лучшая цена", "price": 99999.99, "quantity": 1},
            ],
        }


def test_read_data2() -> None:
    """Тест для функции чтения данных из JSON - файл не найден"""

    with pytest.raises(FileNotFoundError):
        read_data("..data/product.json")


def test_read_data3() -> None:
    """Тест для функции чтения данных из JSON - неверный формат данных"""

    with pytest.raises(JSONDecodeError):
        dir_path = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(dir_path, "..", "src", "product.py")
        read_data(file_path)


def test_created_objects1(make_data: dict) -> None:
    """Тест для функции создания объектов из данных JSON - норма"""

    test_data = [make_data]
    result = created_objects(test_data)
    assert result[0].name == "Телевизоры"
    assert len(list(result[0].products.split("\n"))) - 1 == 2
    assert "New horizonts" in result[0].products
    assert isinstance(result[0], Category)


def test_created_objects2() -> None:
    """Тест для функции создания объектов из данных JSON - пустой список"""

    test_data: list = []
    result = created_objects(test_data)
    assert result == []
    assert isinstance(result, list)


def test_created_objects3(make_data: dict, make_data2: dict) -> None:
    """Тест для функции создания объектов из данных JSON - несколько категорий, норма"""

    test_data = [make_data, make_data2]
    result = created_objects(test_data)
    assert isinstance(result, list)
    assert len(result) == 2
    assert isinstance(result[0], Category)


def test_objects_iterator1(first_category: Category) -> None:
    """Тест для класса ObjectsIterator - норма"""

    result = ObjectsIterator(first_category)
    assert isinstance(result, ObjectsIterator)
    assert next(result) == "Стул, 3500 руб. Остаток: 3 шт."
    assert next(result) == "Стол, 7000 руб. Остаток: 5 шт."


def test_objects_iterator2(first_category: Category) -> None:
    """Тест для класса ObjectsIterator - StopIteration"""

    with pytest.raises(StopIteration):
        result = ObjectsIterator(first_category)
        for _ in range(4):
            next(result)