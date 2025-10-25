# Service Layer Pattern Example (Python)

Este ejemplo demuestra el patrón **Service Layerr** en un sistema de compras.

## Estructura
- `models.py` → Entidades de negocio (Product)
- `repositories.py` → Acceso a datos (simulado)
- `services.py` → Lógica de negocio (compras)
- `main.py` → Ejemplo de uso


---

## 💬 Explicación de la salida

1. **Producto creado:**  
   El repositorio guarda un producto nuevo (“Cámara”, stock 10).

2. **Compra exitosa:**  
   Se compran 3 unidades → stock pasa de 10 a **7**.

3. **Compra fallida:**  
   Intentas comprar 20, pero solo hay 7 → el servicio **detecta la regla de negocio** y devuelve “Stock insuficiente”.

4. **Productos en DB:**  
   Muestra el estado actual del inventario.

---

## 🚀 Cómo probarlo tú misma

1. Crea una carpeta `service_layer_example` en tu escritorio.  
2. Copia cada fragmento de código en los archivos correspondientes.  
3. Asegúrate de tener Python instalado (3.8 o superior).  
4. En la terminal:
   ```bash
   cd service_layer_example
   python main.py
