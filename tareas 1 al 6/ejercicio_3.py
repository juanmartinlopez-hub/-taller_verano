"Dada una lista y un elemento, imprimir la lista a partir de ese elemento. Por ejemplo, si la lista es [4, 8, 3, 2, 7, 5] y el elemento es 3, imprimir [3, 2, 7, 5]"

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
elemento = 4
indice = lista.index(elemento)

print("A partir del elemento", elemento, ":", lista[indice:])

 # Martu: Rehacer. La soluciÃ³n estÃ¡ bien planteada, pero el cÃ³digo estÃ¡ hardcodeado, es decir,
# siempre imprime a partir del elemento 4. DeberÃ­as buscar el Ã­ndice del elemento (almacenado en una variable)