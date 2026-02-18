class Persona :
    edad = 27
    nombre = "Jose"
    
doctor = Persona()
print("Primero se llamaba Jose:", doctor.nombre)
setattr(doctor,"nombre", "Edwin")
#print(doctor.nombre)
print("Ahora se llama:", doctor.nombre)

