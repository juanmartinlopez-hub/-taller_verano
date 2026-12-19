#Dado un número entero, imprimir la cantidad de ceros que hay al final del número.

numero=  20200
texto=str(numero) #lo paso a texto
ceros = 0 #marco cuantos 0 voy contando
i = len(texto) - 1  # arranco desde el último caracter

while i >= 0 and texto[i] == "0": #mientras i sea >= 0 y el caracter siga en 0
    ceros = ceros + 1 #el contador suma 1
    i = i - 1 #me muevo a la izquierda para seguir buscando

print("Cantidad de ceros al final:", ceros)

# Martu: Genial!!! TODO: ¿Existe una solución más corta usando métodos de strings?