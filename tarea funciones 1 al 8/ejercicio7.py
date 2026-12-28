#Dado un número M y una lista con varios diccionarios de la forma {"prod": "manzana", "pre":5.5}, devolver una lista con los M productos más caros. 2, [{"prod":"pan", "pre": 100}, {"prod":"arroz", "pre": 50}, {"prod":"leche", "pre": 90}, {"prod":"carne", "pre": 300}]->[{"prod":"pan", "pre": 100}, {"prod":"carne", "pre": 300}]

def precio(producto):# recibe un producto y devuelve su precio
    return producto["pre"] # busca dentro del diccionario la clave pre y devuelve su valor
def productos_caros(M, lista):
    ordenada = sorted(lista, key=precio, reverse=True)  #sorted ordena los precios y el key lo hace segun el precio, reversed hace que este de mayor a menor
    return ordenada[:M] #me quedo con los M primeros (los más caros)
productos = [ #aca se cambian los valores de la lista para ir probando
    {"prod": "pan", "pre": 100},
    {"prod": "arroz", "pre": 50},
    {"prod": "leche", "pre": 90},
    {"prod": "carne", "pre": 300}
]
print(productos_caros(3, productos))

# Martu: Perfecto!