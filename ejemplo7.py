class Calculadora:
    def __init__(self, n1, n2):
        self.suma = n1 + n2
        self.resta = n1 - n2
        self.multi = n1 * n2
        self.divi = n1 / n2
        
operacion = Calculadora(5, 3)
print(operacion.suma)
