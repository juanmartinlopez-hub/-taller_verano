#Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
#- No forman un triángulo válido.
#- Forman un triángulo equilátero.
#- Forman un triángulo isósceles.
#- Forman un triángulo escaleno.
#Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

long1=(5)
long2=(5)
long3=(5)
#si alguna longitud es menor a la suma de las otras 2 y mayor a 0 entonces:
if long1 > 0 and long2 > 0 and long3 > 0 and long1 < long2 + long3 and long2 < long1 + long3 and long3 < long1 + long2:
    print ("es un triangulo valido")
    if long1==long2 and long2==long3: #comparamos que todos los long sean iguales
        print("es un equilatero")
    elif long1 == long2 or long1 == long3 or long2 == long3: #si cualquiera de los longs coinciden, menos uno, entonces 
        print("es un isosceles")
    else:
        print ("es un escaleno")
else: #si alguna longitud no es menor a la suma de las otras 2 y mayor a 0 entonces
    print ("no es un triangulo valido")


# Martu: Bien!! Para simplificar un poco el código podrías intentar dividir la condición del triángulo válido en 
# más de un solo if (el uso de los paréntesis en las condiciones también es importante). También, podrías usar 
# conjuntos para determinar si todos los lados son iguales o si hay duplicados :)