# Clase Usuario (misma del ejercicio anterior)
class Usuario:

    def __init__(self, username, email, rol):
        self.username = username
        self.email = email
        self.rol = rol
        self.estado = "Inactivo"


    def mostrar_perfil(self):
        print("Username:", self.username)
        print("Email:", self.email)
        print("Rol:", self.rol)
        print("Estado:", self.estado)
        print("-------------------------")


    def activar_cuenta(self):
        self.estado = "Activo"



# ====== BLOQUE PRINCIPAL ======

# Crear un usuario
usuario = Usuario("mario123", "mario@gmail.com", "Invitado")


# 🔎 1. Verificación con hasattr()
print("1. VERIFICACIÓN")
tiene_password = hasattr(usuario, "password")

print("¿El usuario tiene atributo password?:", tiene_password)
print("-------------------------")


# 📧 2. Obtención con getattr()
print("2. OBTENCIÓN")
correo = getattr(usuario, "email")

print("Correo del usuario:", correo)
print("-------------------------")


# 🔧 3. Modificación con setattr()
print("3. MODIFICACIÓN")

print("Rol antes del cambio:", usuario.rol)

setattr(usuario, "rol", "Administrador")

print("Rol después del cambio:", usuario.rol)
print("-------------------------")


# 🗑️ 4. Eliminación con delattr()
print("4. ELIMINACIÓN")

# Crear atributo temporal
usuario.sesion_id = "ABC123XYZ"

print("Sesión creada:", usuario.sesion_id)

# Eliminar atributo
delattr(usuario, "sesion_id")

# Verificar eliminación
print("¿Existe sesion_id después de eliminarlo?:", hasattr(usuario, "sesion_id"))
