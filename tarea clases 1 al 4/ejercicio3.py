#Crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. Crear un método que calcule el área. Crear un método que calcule el perímetro.
class Circulo: #creamos la calse
    def __init__(self, radio): #creamos el constructor
        self.radio = radio  #asignamos el radio
    def calcular_area(self):
        return 3.14159 * self.radio ** 2 #calculamos el area con pi por el radio que asignamos, elevado a la 2
    def calcular_perimetro(self):
        return 2 * 3.14159 * self.radio #y calculamos le perimetro con 2 por pi por radio

circulo = Circulo(5) #le asignamos el radio al circulo
#imprimimos el area y el perimetro del circulo
print (circulo.calcular_area())
print (circulo.calcular_perimetro())

# Martu: Muy bien!! Te recomiendo que uses la librería math para obtener el valor de pi en lugar de escribirlo manualmente!