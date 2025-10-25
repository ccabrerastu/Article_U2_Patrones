
from repositories import ProductRepository
from services import ProductService

if __name__ == "__main__":
    repo = ProductRepository()
    service = ProductService(repo)

    # Crear producto
    p = service.create_product(1, "Cámara", 10)
    print("Producto creado:", p)

    # Compra exitosa
    print(service.buy_product(1, 3))

    # Compra fallida (más de lo que hay)
    print(service.buy_product(1, 20))

    # Mostrar productos en la "base de datos"
    print("Productos en DB:", repo.list_all())
