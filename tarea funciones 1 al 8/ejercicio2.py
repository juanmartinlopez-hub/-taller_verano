#Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena. ".....casa"->5.

def contar_puntos(cadena):
    contador = 0 #iniciamos el contador en 0
    for caracter in cadena: #recorremos la cadena caracter por caracter
        if caracter == ".": #si el caracter es un punto, entonces
            contador += 1 #sumamos 1 al contador
        else: #si no es un punto, entonces
            break #salimos del for
    return contador #devolvemos el contador
print(contar_puntos(".....casa.")) #imprimimos la cantidad de puntos que tiene la cadena

# Martu: Excelente!!!