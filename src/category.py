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

        self.__products.append(new_product)
        Category.product_count += 1


    @property
    def products(self) -> str:
        """Геттер, который выводит список товаров в формате строки"""

        products_str = ""
        for product in self.__products:
            products_str += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return products_str



# if __name__ == "__main__":
#
#     category1 = Category("Мебель", "Мебель для кухни, рабочих офисов", [
#         Product("Стул","Мебель для кухни",3500,3),
#         Product("Стол","Мебель для кухни",7000,5)
#     ])
#
#     print(category1.products)
#     print(category1.products[0].name)
