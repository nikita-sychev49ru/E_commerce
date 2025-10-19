from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Абстрактный класс для создания продуктов"""

    @classmethod
    @abstractmethod
    def new_product(cls, *args, **kwargs):
        """Абстрактный метод для создания экземпляров подклассов"""

        pass
