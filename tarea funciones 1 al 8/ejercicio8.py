#Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None. "Esto es una estatua", "st"->13 / "Esto es una estatua", "una" -> None

def segunda_aparicion(c1, c2): #declara la funcion de la cadena que busca y la que quiero encontrar
    primera = c1.find(c2) #busco la primera vez (-1 si no aparece)
    if primera == -1: #si la primera vez no aparecio, entonces
        return None #no aparecio nunca
    segunda = c1.find(c2, primera + 1) #busco de nuevo, empezando despues de la primera
    if segunda == -1: #si no aparece la segunda vez, entonces
        return None #aparecio solo una vez
    return segunda #devuelvo la posicion de la segunda aparicion

print(segunda_aparicion("Esto es una estatua", "st"))
print(segunda_aparicion("Esto es una estatua", "una"))

# Martu: Genial!