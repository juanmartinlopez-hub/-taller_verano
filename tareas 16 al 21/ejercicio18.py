#El programa genera un número secreto entre 1 y 100.

#import random # poner esta línea al principio para importar la librería de generación de números aleatorios.

#nume=random.randint(1, 100) # Esta línea genera un número aleatorio entre 1 y 100, curiosamente, incluido el 100!

#El usuario debe intentar adivinarlo ingresando números.
#Después de cada intento, el programa debe indicar si el número secreto es mayor o menor que el ingresado.
#Cuando el usuario acierta, debe felicitarlo e imprimir la cantidad de intentos realizados.

import random
nume=random.randint(1, 100)
intento = input("ingresa un numero: ") #pongo input para ingresar el numero
intento = int(intento) #el numero lo paso a entero porque estaba en texto
intentos = 1 #para poner cuantos intentos vas
while (not intento == nume): #mientras intento no sea igual a numero, entonces
    if intento>nume: #si intento es mayor a nume entonces
     print("el numero secreto es menor al que usted ingreso")
     intento = int(input("ingresa un numero: ")) #input para intentar de nuevo
    elif intento<nume: #sino, si intento es menor a nume, entonces
     print("el numero secreto es mayor al que usted ingreso")
     intento = int(input("ingresa un numero: ")) #otro input para intnetar de nuevo

    intentos += 1 #se suma más un intento y se repite hasta acertar
print("usted acerto el numero, felicidades!!!")
print ("usted hizo",intentos,"intentos")

# Martu: Excelente!!