#Dada una lista, el primer elemento debe pasar al final. Si la lista está vacía o tiene un único elemento, debe quedar igual

# TODO (Martu): Por favor, crear una carpeta dedicada a los ejercicios 7-15 :)

lista = [1, 2, 3, 4, 5]
if len(lista) > 1:
    primero = lista[0] # guardo el primer elemento
    del lista[0] #borro el primer elemento de la lista
    lista.append(primero) #lo agrego al final de la lista
print(lista)

# Martu: Muy bien!! TODO: ¿Cómo resolverías esto usando slicing?