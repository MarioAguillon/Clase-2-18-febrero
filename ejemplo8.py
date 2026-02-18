class Persona:
    #edad = 27
    nombre = "Jose"
    
doctor = Persona()
#print("La edad es:", doctor.edad)

#print("La edad es:", getattr(doctor, "edad"))
print("El doctor tiene una edad de?", hasattr(doctor,"edad"))


