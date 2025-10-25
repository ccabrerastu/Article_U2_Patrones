from models import Product
from repositories import ProductRepository

class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repo = repository

    def create_product(self, id, name, stock):
        product = Product(id, name, stock)
        self.repo.add(product)
        return product

    def buy_product(self, product_id, quantity):
        product = self.repo.get(product_id)
        if not product:
            return "❌ Producto no encontrado"

        if product.stock >= quantity:
            product.stock -= quantity
            self.repo.update(product)
            return f"✅ Compra exitosa. Stock ahora: {product.stock}"
        else:
            return "⚠️ Stock insuficiente"
