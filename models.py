class Product:
    def __init__(self, id, name, stock):
        self.id = id
        self.name = name
        self.stock = stock

    def __repr__(self):
        return f"<Product id={self.id} name='{self.name}' stock={self.stock}>"
