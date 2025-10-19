from src.product import Product


class Category:
    """Класс для создания категорий товаров"""

    name: str
    description: str
    products: list
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list | None):
        self.name = name
        self.description = description
        self.__products = products if products else []
        Category.product_count = +len(products) if products else 0
        Category.category_count = +1

    def add_product(self, new_product: Product) -> None:
        """Функция для добавления нового товара с использованием экземпляра Product"""

        if not isinstance(new_product, Product):
            raise TypeError("В категорию можно добавлять только продукты!")
        else:
            self.__products.append(new_product)
            Category.product_count += 1

    @property
    def products(self) -> str:
        """Геттер, который выводит список товаров в формате строки"""

        products_str = ""
        for product in self.__products:
            products_str += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return products_str

    def __str__(self) -> str:
        """Метод возвращает содержимое объекта класса Category в виде строки"""

        total_quantity = 0
        for product in self.__products:
            total_quantity += product.quantity
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def middle_price(self) -> int | float:
        """Подсчет средней цены товаров в категории"""

        try:
            total_price = sum([product.price for product in self.__products])
            total_count = len(self.__products)
            return round(total_price / total_count, 2)
        except ZeroDivisionError:
            return 0
