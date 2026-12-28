#Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. "Acá tenemos 2 dígitos"->1
def contar_digitos(cadena):
    contador =0
    for caracter in cadena: #recorremos la cadena caracter por caracter
       if caracter.isdigit():#el isdigit devuelve true si el caracter es un dígito (0-9)
            contador = contador + 1 #sumamos 1 al contador
    return contador

print(contar_digitos("aca tenemos 333 dígitos"))

# Martu: Excelente!