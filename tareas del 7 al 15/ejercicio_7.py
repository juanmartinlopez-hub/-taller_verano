#Dada una lista, el primer elemento debe pasar al final. Si la lista est? vac?a o tiene un ?nico elemento, debe quedar igual

# TODO (Martu): Por favor, crear una carpeta dedicada a los ejercicios 7-15 :)

lista = [1, 2, 3, 4, 5]
if len(lista) > 1:
    primero = lista[0] # guardo el primer elemento
    del lista[0] #borro el primer elemento de la lista
    lista.append(primero) #lo agrego al final de la lista
print(lista)

# Martu: Muy bien!! TODO: ?C?mo resolver?as esto usando slicing?
# Respuesta: usando slicing agarro la lista sin el primer elemento y le concateno el primero al final.
# Ejemplo con este mismo problema:
# lista = [1, 2, 3, 4, 5]
# if len(lista) > 1:
#     lista = lista[1:] + [lista[0]]   # [2, 3, 4, 5] + [1] = [2, 3, 4, 5, 1]
# print(lista)  # imprime [2, 3, 4, 5, 1]
