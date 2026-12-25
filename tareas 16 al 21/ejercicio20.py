#Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
#- No forman un triángulo válido.
#- Forman un triángulo equilátero.
#- Forman un triángulo isósceles.
#- Forman un triángulo escaleno.
#Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

long1=(5)
long2=(5)
long3=(5)
#nos fijamos que todos los lados sean mayores a 0
if (long1 > 0) and (long2 > 0) and (long3 > 0):
    #vemos si algun triangulo no cumple lo de la suma de los otros 2 debe ser mayor que 0 
    if (long1 < long2 + long3) and (long2 < long1 + long3) and (long3 < long1 + long2):
        #si un triángulo válido vemos si es equilátero, isósceles o escaleno
        lados = {long1, long2, long3}
        #si tiene 1 elemento, todos los lados son iguales
        if len(lados) == 1:
            print("es un triángulo equilátero")
        #si tiene 2 elementos, hay un par de lados iguales
        elif len(lados) == 2:
            print("es un triángulo isósceles")
        #si tiene 3 elementos, todos los lados son distintos
        else:
            print("es un triángulo escaleno")
    #si no cumple con la suma de los otros 2 lados, no es un triangulo valido
    else:
        print("no es un triángulo válido")
#si algun lado es menor o igual a 0, tampoco es un triángulo válido
else:
    print("no es un triángulo válido")
# Martu: Bien!! Para simplificar un poco el código podrías intentar dividir la condición del triángulo válido en 
# más de un solo if (el uso de los paréntesis en las condiciones también es importante). También, podrías usar 
# conjuntos para determinar si todos los lados son iguales o si hay duplicados :)

# Martu: Excelente!!