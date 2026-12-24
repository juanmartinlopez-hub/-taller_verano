#Dada una lista de palabras, generar un diccionario cuyas claves sean las palabras y cuyos valores sean la cantidad de letras.

lista=["hola","como","estas"]
longitudes = {} #pongo {} para que se cree el diccionario
for i in lista: #recorro la lista una por una
    longitudes[i] = len(i)   #en cada elemento de la lista, saco la cantidad de letras
print(longitudes)

# Martu: Bien!!