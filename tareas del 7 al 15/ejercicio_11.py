# Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final de la lista. 
# El valor de N es menor a la longitud de la lista.

lista= [1,2,3,4,5,6]
N = 3

primeros = lista[:N] #agarro los primeros N elementos
resto = lista[N:] #agarro el resto de la lista

lista = resto + primeros #pongo el resto primero y los N al final
print(lista)

# Martu: Excelente!!