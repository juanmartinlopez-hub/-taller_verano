# Agregar el atributo hambre, que va a tener un valor entre 0 y 5. 0 es no hambriento, 5 es muy hambriento. Cuando se crea, arranca en nivel 3. Crear un método de instancia alimentar, que reciba una cantidad de comida y disminuya el hambre en esa cantidad. Si el hambre llega a 0, imprimir "Estoy lleno!".
class Perro: #creamos la clase perro
 def __init__(self, color, nombre, raza,edad,hambre): #le ponemos los atributos
    self.color = color
    self.nombre = nombre
    self.raza = raza
    self.edad = edad
    self.hambre = hambre
 def feliz_cumple(self): #creamos el metodo
        self.edad+=1 #a la edad le sumamos 1
 def alimentar(self, cantidad): #creamos el metodo alimentar
        self.hambre = max(0, self.hambre - cantidad) #disminuimos el hambre en la cantidad que recibe el metodo
        if self.hambre == 0: #si el hambre llega a 0, entonces
              print ("estoy lleno!") #imprimimos estoy lleno

perrito= Perro("negro","firulais","labrador",3,3) #le asignamos los atributos al perrito
#imprimimos los atributos del perrito
print (perrito.color)
print (perrito.nombre)
print (perrito.raza)
print ("edad del perrito",(perrito.edad))
print ("hambre del perrito",(perrito.hambre))
 #llamamos al metodo
perrito.alimentar(25)
perrito.feliz_cumple()
#cuando lo llamamos el perrito cumple un año y lo alimentamos
print ("edad del perrito",(perrito.edad)) #imprimimos de nuevo la edad
print ("hambre del perrito",(perrito.hambre)) #imprimo de nuevo el hambre del perrito

# Martu: Bien!! Revisar el valor de la edad y la indentación del código! Lo que sí tenés que rehacer es la asignación 
# del valor hambre, que es un valor por defecto que debería arrancar en 3.