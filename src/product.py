from typing import Any

from src.base import BaseProduct
from src.print_mixin import PrintMixin


class Product(BaseProduct, PrintMixin):
    """Класс служит для представления товаров"""

    name: str
    description: str
    __price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        if quantity > 0:
            self.name = name
            self.description = description
            self.__price = price
            self.quantity = quantity
            super().__init__()
        else:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

    @classmethod
    def new_product(cls, product_data: dict) -> "Product":
        return cls(
            name=product_data["name"],
            description=product_data["description"],
            price=product_data["price"],
            quantity=product_data["quantity"],
        )

    @property
    def price(self) -> float:
        price = self.__price
        return price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        else:
            self.__price = new_price

    def __str__(self) -> str:
        """Метод, возвращающий содержание объекта Product в виде строки"""

        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> Any:
        """Метод, позволяющий вычислить общую стоимость (цена*кол-во) нескольких товаров"""

        if not isinstance(other, type(self)):
            raise TypeError("Можно складывать только объекты одного класса")
        else:
            total_sum = (self.__price * self.quantity) + (other.__price * other.quantity)
            return total_sum


class Smartphone(Product):
    """Подкласс продуктов - смартфоны"""

    efficiency: float
    model: str
    memory: int
    color: str

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        """Инициализатор для объектов подкласса Smartphone"""

        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Подкласс продуктов - газонная трава"""

    country: str
    germination_period: str
    color: str

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        """Инициализатор для объектов подкласса LawnGrass"""

        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color
