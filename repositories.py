class ProductRepository:
    def __init__(self):
        self.products = {}  # simulamos una base de datos con un diccionario

    def add(self, product):
        self.products[product.id] = product
        return product

    def get(self, product_id):
        return self.products.get(product_id)

    def list_all(self):
        return list(self.products.values())

    def update(self, product):
        self.products[product.id] = product
