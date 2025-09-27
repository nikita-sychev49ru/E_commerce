from unicodedata import category
from src.product import Product


class Category:
    """Класс для создания категорий товаров"""

    name: str
    description: str
    products: list
    category_count = 0
    product_count = 0

    def __init__(self, name, description, products=None):
        self.name = name
        self.description = description
        self.products = products if products else []
        Category.product_count =+ len(products) if products else 0
        Category.category_count =+ 1


# if __name__ == "__main__":
#     category1 = Category("Мебель", "Мебель для кухни, рабочих офисов", [
#         Product("Стул","Мебель для кухни",3500,3),
#         Product("Стол","Мебель для кухни",7000,5)
#     ])
#     print(category1.products[0].name)