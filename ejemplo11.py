class Persona:
    def __init__(self, nombre, ano):
        self.nombre = nombre
        self.ano = ano
        
    def Descripcion (self):
        return "{} nacio {}".format(self.nombre, self.ano)
    
    def Comentario(self, frase):
        return "{} tiene {}". format(self.nombre, frase)

doctor = Persona("Jose", "en el año 2000")
print(doctor.Descripcion())
print(doctor.Comentario("Tiene 26 años"))