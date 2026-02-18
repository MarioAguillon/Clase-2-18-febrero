class Productos():
    def __init__(self, precio, cantidad, nombre):
        self.precio = precio
        self.cantidad = cantidad
        self.nombre = nombre

    def calculo_total(self):
        return self.precio * self.cantidad


El_producto = Productos(8000, 5, "Edwin")


print(f"{El_producto.nombre} El Total es = {El_producto.calculo_total()}")