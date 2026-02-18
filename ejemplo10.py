class Persona :
    edad = 27
    nombre = "Jose"
    pais = "Colombia"
    
doctor = Persona()
delattr(Persona, "pais")
print(doctor.edad)
print(doctor.nombre)
print(doctor.pais)

