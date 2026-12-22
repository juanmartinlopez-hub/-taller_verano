#Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones, o False en caso contrario:
#- Tiene exactamente nueve caracteres.
#- Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
#- Los tres caracteres centrales son diferentes entre sí.

cadena= "ABC123CBA"
if len(cadena) == 9:
    primeros = cadena[:3]          # los primeros 3 caracteres
    ultimos = cadena[-3:]          # los últimos 3 caracteres
    centrales = cadena[3:6]        # los 3 caracteres del medio
    condicion1= primeros==ultimos [::-1] #comparo los primeros con los ultimos
    condicion2= not (centrales[0] == centrales[1] or centrales[0] == centrales[2] or centrales[1] == centrales[2]) #comparamos los centrales para ver si son diferentes
    if condicion1 == condicion2:
        print(True)
    else:
        print(False)
else:
    print(False)

# Martu: Genial!! En la condición 2, te recomiendo que en vez de usar "not" uses != para comparar directamente si los caracteres son diferentes,
# no hay ninguna diferencia en el resultado, pero es un poco más fácil de entender (no hablo solo de la lectura, si no que también de
# la escritura)... :)