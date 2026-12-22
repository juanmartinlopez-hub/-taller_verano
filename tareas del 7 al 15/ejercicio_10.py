#Dado un n?mero entero, imprimir la cantidad de ceros que hay al final del n?mero.

numero=  20200
texto=str(numero) #lo paso a texto
ceros = 0 #marco cuantos 0 voy contando
i = len(texto) - 1  # arranco desde el ?ltimo caracter

while i >= 0 and texto[i] == "0": #mientras i sea >= 0 y el caracter siga en 0
    ceros = ceros + 1 #el contador suma 1
    i = i - 1 #me muevo a la izquierda para seguir buscando

print("Cantidad de ceros al final:", ceros)

# Martu: Genial!!! TODO: ?Existe una soluci?n m?s corta usando m?todos de strings?
# Respuesta: si, con rstrip("0") que saca los ceros del final y comparo los largos.
# Ejemplo con este mismo problema:
# numero = 20200
# texto = str(numero)                          # "20200"
# ceros = len(texto) - len(texto.rstrip("0"))  # len("20200") - len("202") = 5 - 3 = 2
# print("Cantidad de ceros al final:", ceros)  # imprime 2
