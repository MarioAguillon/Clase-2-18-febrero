# Crear una clase Usuario
class Usuario:

    # Definir el método constructor __init__ que reciba username, email y rol
    def __init__(self, username, email, rol):
        self.username = username
        self.email = email
        self.rol = rol
        
        # Reto: atributo estado por defecto
        self.estado = "Inactivo"


    # Crear un método llamado mostrar_perfil
    # que imprima los datos usando el formato self.atributo
    def mostrar_perfil(self):
        print("Username:", self.username)
        print("Email:", self.email)
        print("Rol:", self.rol)
        print("Estado:", self.estado)
        print("-------------------------")


    # Método del reto: activar cuenta
    def activar_cuenta(self):
        self.estado = "Activo"


# Instanciar al menos dos usuarios con datos diferentes
usuario1 = Usuario("mario123", "mario@gmail.com", "Administrador")
usuario2 = Usuario("claudia89", "claudia@gmail.com", "Cliente")


# Ejecutar el método de mostrar perfil para cada uno
usuario1.mostrar_perfil()
usuario2.mostrar_perfil()


# Activar cuentas (Reto)
usuario1.activar_cuenta()
usuario2.activar_cuenta()


# Mostrar nuevamente el perfil ya activado
usuario1.mostrar_perfil()
usuario2.mostrar_perfil()
