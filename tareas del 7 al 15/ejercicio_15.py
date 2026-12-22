#Un robot explora un terreno representado por un diccionario cuyas claves son tuplas de coordenadas (x, y) y cuyos valores indican el contenido de cada posición.
#mapa = {(0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"}
#Dada la posición actual del robot y un desplazamiento (dx, dy):
#- Calcular las coordenadas de destino.
#- Indicar si el destino pertenece a la zona explorada.
#- Indicar si es posible desplazarse hasta allí (la posición debe estar registrada y no contener un obstáculo).
#El programa debe funcionar también cuando el destino no existe en el diccionario, sin generar un error.
mapa = {  (0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"
}
posicion = (0, 0) #posicion inicial del robot
#hay que cambiar el valor de esto para que el robot se mueva
dx = 1
dy = 0

#calculo las coordenadas de destino sumando el desplazamiento
destino = (posicion[0] + dx, posicion[1] + dy)
print("Destino:", destino)

#me fijo si el destino pertenece a la zona explorada
if destino in mapa:
    print("Pertenece a la zona explorada: True")

    #me fijo si esta registrada y no es obstaculo
    if mapa[destino] != "obstaculo":
        print("Es posible desplazarse: True")
    else:
        print("Es posible desplazarse: False")
else:
    #si no esta en el mapa, no pertenece a la zona explorada y no se puede ir
    print("Pertenece a la zona explorada: False")
    print("Es posible desplazarse: False")

# Martu: Muy bien!!