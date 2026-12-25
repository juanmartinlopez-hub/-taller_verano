#Un robot tiene tres sensores de distancia: uno frontal, uno izquierdo y uno derecho. Un obstáculo se considera cercano cuando está a menos de 20 cm.
#Generar aleatoriamente para cada sensor un nro entre 1 y 40 (frontal, izquierdo, derecho).
#Determinar qué acción debe realizar el robot según las siguientes reglas:
#- Si no tiene un obstáculo cercano adelante, avanzar.
#- Si tiene un obstáculo adelante y ambos lados tienen obstáculo, retroceder.
#- Si tiene un obstáculo adelante y ambos lados están libres, girar hacia el lado que tenga mayor distancia. En caso de empate, girar a la derecha.
#- Si tiene un obstáculo adelante y sólo uno de los lados está libre, girar hacia ese lado.
#Ejemplo: frontal = 10 cm, izquierdo = 35 cm, derecho = 60 cm.
#Resultado: "Girar a la derecha".
#Esta acción se debe repetir 20 veces (que genere los nros aleatorios y que luego imprima hacia dónde va).
import random
for i in range(20):
    frontal = random.randint(1, 40)
    izquierdo = random.randint(1, 40)
    derecho = random.randint(1, 40)
    print(f"Frontal: {frontal}, Izquierdo: {izquierdo}, Derecho: {derecho}")

    #si no hay un obstaculo adelante, avanzar
    if frontal > 20:
        print("avanzar")
    #si hay un obstáculo adelante, evaluamos los lados
    else:
        #si los dos lados tienen obstáculo, retroceder
        if izquierdo < 20 and derecho < 20:
            print("retroceder")
        #si ambos lados están libres, girar al que tenga mayor distancia
        elif izquierdo > 20 and derecho > 20:
            if derecho > izquierdo:
                print("gira a la derecha")
            else:
                print("gira a la derecha")  #si termina en empate gira a la derecha
        #si solo un lado está libre, girar hacia ese lado
        elif izquierdo > 20:
            print("gira a la izquierda")
        else:
            print("gira a la derecha")
# Martu: Genial!! Como TODO, podrías simplificar las condiciones. Por ejemplo, podrías primero preguntar si hay obstáculo 
# adelante y luego evaluar los lados, en lugar de repetir tantas veces la condición frontal < 20. Además, fijate que la
# indentación para anidar el código a los bucles y a las condiciones es de 4 espacios :)

# Martu: Muy bien!!! Eso sí, acordate de la indentación. Fijate que el mismo VSC te marca con una línea blanca el lugar donde 
# debería ir el código de cada bloque.