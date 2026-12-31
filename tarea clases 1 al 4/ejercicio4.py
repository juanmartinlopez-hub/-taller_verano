#Crear la clase RobotLucha, con el atributo fuerza (valor entre 1 y 10), y vivo (valor True o False, arranca en True). 
# Crear el constructor que recibe la fuerza. Crear un método agregarFuerza(valor), que aumenta la fuerza en ese valor, no superando 10. 
# Crear el método de instancia luchar(otroRobot), que recibe otro robot y devuelve True o False si ganó el robot que recibió el método, 
# y disminuye su fuerza en el valor de fuerza que tenía el otro robot. El robot que pierde pasa su atributo vivo a False.

class RobotLucha: #creamos la clase
    def __init__(self,fuerza): #creamos el constructor
        self.fuerza = fuerza #asignamos la fuerza
        self.vivo = True #asignamos el atributo vivo en true
    def agregarFuerza(self,valor): #creamos el metodo agregar fuerza
        self.fuerza += valor #le sumamos el valor que recibe el metodo a la fuerza
        if self.fuerza > 10: #si la fuerza es mayor a 10, entonces
            self.fuerza = 10 #la fuerza es igual a 10
    def luchar(self,otroRobot): #creamos el metodo luchar
        if self.fuerza > otroRobot.fuerza: #si la fuerza del robot es mayor a la fuerza del otro robot, entonces
            self.fuerza -= otroRobot.fuerza #le restamos la fuerza del otro robot a la fuerza del robot que recibe el metodo
            otroRobot.vivo = False #el otro robot pasa a estar muerto
            return True #devuelve True
        else: #sino, entonces
            otroRobot.fuerza -= self.fuerza #le restamos la fuerza del robot a la fuerza del otro robot
            self.vivo= False #el robot que recibe el metodo pasa a estar muerto
            return False #devuelve false
r1=RobotLucha(8)
r2=RobotLucha(10)
print(r1.fuerza) #8
print(r2.fuerza) #6
print(r1.luchar(r2)) #True
print(r1.fuerza) #2
print(r2.vivo) #False

# Martu: Perfecto! Lo único que te faltaría agregar, es la disminución de la fuerza del robot que pierde en el método luchar.