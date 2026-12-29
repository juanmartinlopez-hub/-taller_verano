# Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un . "esto es ejemplo"->"Esto es ejemplo."
def corregido(cadena):
    if cadena == "":#si esta vacia, la devuelvo como esta
        return cadena
    resultado = cadena[0].upper() + cadena[1:]  #se convierte la primera letra en mayúscula
    while len(resultado) > 0 and resultado[-1] == ".": #mientras el ultimo caracter sea un punto, lo elimino
        resultado = resultado[:-1]
    resultado = resultado + "."#agrego un solo punto final
    return resultado #devuevlo el resultado corregido
print(corregido("cadena corregida"))


# Martu: Bien! Como TODO, manejá tammbién casos de cadenas vacías y cadenas que ya tengan (uno o varios) punto final :).