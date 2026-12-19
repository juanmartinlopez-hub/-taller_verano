#Dada una cadena, generar una nueva cadena colocando primero los caracteres de las posiciones pares y luego los de las posiciones impares.
# A partir de la cadena cifrada, reconstruir la cadena original. Debe funcionar tanto para cadenas de longitud par como impar.

cadena=("HOLACOMOESTAS")
pares=(cadena[::2])
print ("pares",pares)
impares= (cadena[1::2])
print ("impares",impares)
cifrado= pares+impares
print ("cifrado",cifrado)

cantidad_pares = (len(cifrado) + 1) // 2  # cuántas venían de posiciones pares # NOTE (Martu): Por qué no hacer len(pares) directamente?
pares = cifrado[:cantidad_pares]          # "ACEG"
impares = cifrado[cantidad_pares:]        # "BDF"
original = ""
i = 0
while i < len(impares):                      # junto uno de cada uno
    original = original + pares[i] + impares[i] #una par, otra impar
    i = i + 1
if len(pares) > len(impares):                 # si el largo era impar, sobra una letra en pares
    original = original + pares[i]
print("reconstruido:", original)

# Martu: Muy bien!! El único detalle es que podrías usar len(pares) en lugar de calcular cantidad_pares, pero funciona :)
