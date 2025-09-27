
class Category:
    """Класс для создания категорий товаров"""

    name: str
    description: str
    products: list
    count_categories = 0
    count_product = 0

    def __init__(self, name, description, products):
        self.name = name
        self.description = description
        self.products = products
        Category.count_product =+ len(products)
        Category.count_categories =+ 1