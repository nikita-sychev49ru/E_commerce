class PrintMixin:
    name: str
    description: str
    price: float
    quantity: int

    def __init__(self) -> None:
        """Инициализатор для объектов класса PrintMixin"""

        super().__init__()
        print(repr(self))

    def __repr__(self) -> str:
        """Выводит в консоль описание вновь созданного экземпляра класса
        в формате: Product('Продукт1', 'Описание продукта', 1200, 10)"""

        super().__repr__()
        return f"{self.__class__.__name__}('{self.name}', '{self.description}', {self.price}, {self.quantity})"
