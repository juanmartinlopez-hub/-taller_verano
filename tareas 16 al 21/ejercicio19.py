#Dado un número entero positivo, realizar repetidamente las siguientes operaciones:
#- Si es par, dividirlo por 2.
#- Si es impar, multiplicarlo por 3 y sumarle 1.
#- Terminar cuando el número llegue a 1.
#Imprimir los valores obtenidos y la cantidad de operaciones realizadas.

num=(20) #aca se cambia el numero por el que queramos
operaciones=0 #con este despues vemos cuantas operaciones haces

while (num!=1): #mientras num no sea igual a 1 entonces
    if num % 2 == 0: #si el resto de num es igual a 0
       print("es par")
       num=num//2
    else: #si el resto de num da como sobra 1 o más
       print ("es impar")
       num=num*3+1
    print(num)

    operaciones+=1

print ("la cantidad de operaciones realizadas son",operaciones)

# Martu: Muy bien! Eso sí, no definas el número entero usando paréntesis, con solo num = 20 alcanza.