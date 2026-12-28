#1. Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres. Si tiene un nro impar de caracteres, completar el último par con guión bajo. "Un ejemplar"->["Un", " e", "je", "mp","la", "r_"] 

def dividir_cadena(cadena): #declaramos la funcion que recibe como parametro la cadena
    if len(cadena) % 2 != 0: #si la longitud de la cadena es impar entonces
        cadena += "_" #se agrega el guion al final
    return [cadena[i:i+2] for i in range(0, len(cadena), 2)] #se devuelve la lista de subcadenas
print(dividir_cadena("holaa")) #imprimimos la cadena

# Martu: Muy bien!!