# 1. Crear una clase llamada Producto
class Producto:

    # 2. Definir un método llamado calcular_total(self, precio, cantidad)
    def calcular_total(self, precio, cantidad):

        # 3. Realizar la operación matemática y devolver el resultado
        total = precio * cantidad
        return total


# 4. Instanciar la clase como mi_producto
mi_producto = Producto()


# 5. Llamar al método pasando valores numéricos y mostrar el total en consola
resultado = mi_producto.calcular_total(75000, 17)

print("El total de la venta es:", resultado)
