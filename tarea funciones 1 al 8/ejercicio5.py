#Dado una cadena, devolver la cadena con cada palabra invertida. La cadena tiene sólo caracteres alfanuméricos y espacios. "Esto es ejemplo"->"otsE se olpmeje"

def invertir_cadena(cadena):
    palabras = cadena.split() #separamos la cadena en palabras
    palabras_invertidas = [palabra[::-1] #invertimos cada palabra usando slicing
       for palabra in palabras] #pasamos cada palabra a la lista de palabras invertidas
    return " ".join(palabras_invertidas) #unimos las palabras invertidas en una cadena
print(invertir_cadena("esto es un ejemplo"))

# Martu: Muy bien!!