" Dada una lista, imprimirla al revés."

lista= [1,2,3,4,5,6,7,8,9,10]

print (lista[::-1])

# Martu: Perfecto! TODO: ¿Existe otra forma de invertir una lista sin usar slicing?

#si, hay varias, por ejemplo el .reverse que revierte la lista original
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lista.reverse()
print(lista)
#y el reversed que devuelve un iterator desde atras hacia adelante
lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(reversed(lista)))
# Respuesta: .reverse() modifica la lista original; reversed() devuelve un iterador sin modificarla

# Martu: Excelente!!!