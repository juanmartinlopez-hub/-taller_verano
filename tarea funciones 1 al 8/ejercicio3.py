#Dado un conjunto de números, y un número aparte, devolver cuál es el número del conjunto más cercano al dado. {4,6,12,15,22}, 9->6 (podría haber devuelto 12 también)

def mas_cercano(numeros, numero):
    cercano = None #guardo el numero más cercano encontrado
    for n in numeros: #recorro cada numero del conjunto
        distancia = abs(n - numero) #que tan lejos esta n de numero
        if cercano is None or distancia < abs(cercano - numero): #si es el primero (cercano es none) o esta más cerca que el que tenia guardado, entonces
            cercano = n
    return cercano#devuelvo el más cercano
conjunto = {4, 6, 12, 15, 22}
numero = 100
print(mas_cercano(conjunto, numero))

# Martu: Excelente!!