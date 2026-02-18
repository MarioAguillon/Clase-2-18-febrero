# 1 y 2. Crear la clase vacía usando pass
class Jugador:
    pass


# 3. Instanciar dos objetos
jugador1 = Jugador()
jugador2 = Jugador()


# 4. Asignar atributos manualmente (fuera de la clase)

# Datos del jugador 1
jugador1.nombre = "Luis Diaz"
jugador1.posicion = "Delantero"
jugador1.numero_camiseta = 7

# Datos del jugador 2
jugador2.nombre = "Oscar Cordoba"
jugador2.posicion = "Portero"
jugador2.numero_camiseta = 1


# 5. Imprimir presentación de cada jugador

print("A continuación vemos al Jugador 1:")
print("Nombre:", jugador1.nombre)
print("Posición:", jugador1.posicion)
print("Número de camiseta:", jugador1.numero_camiseta)

print("\nA continuación vemos al Jugador 2:")
print("Nombre:", jugador2.nombre)
print("Posición:", jugador2.posicion)
print("Número de camiseta:", jugador2.numero_camiseta)
