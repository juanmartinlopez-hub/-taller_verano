#Crear la clase Perro, con los atributos color, nombre, edad, raza.
#Crear el constructor que recibe color, nombre y raza. La edad por defecto es 0.
#Crear un método que imprima todos los atributos.
#Crear un método de instancia felizCumple, que aumenta la edad en 1.
class Perro: #creamos la clase perro
 def __init__(self, color, nombre, raza,edad): #le ponemos los atributos
    self.color = color
    self.nombre = nombre
    self.raza = raza
    self.edad = edad
 def feliz_cumple(self): #creamos el metodo
        self.edad+=1 #a la edad le sumamos 1

perrito= Perro("negro","firulais","labrador",3) #le asignamos los atributos al perrito
#imprimimos los atributos del perrito
print (perrito.color)
print (perrito.nombre)
print (perrito.raza)
print (perrito.edad)
perrito.feliz_cumple() #llamamos al metodo
#cuando lo llamamos el perrito cumple un año
print (perrito.edad) #imprimimos de nuevo la edad

# Martu: Rehacer. Tenés que agregar un método de instancia que imprima todos los atributos del perro... Además, la edad debería
# tener un valor por defecto de 0 :)