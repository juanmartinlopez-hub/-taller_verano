# Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un . "esto es ejemplo"->"Esto es ejemplo."
def corregido(cadena):
    resultado = cadena[0].upper() + cadena[1:] #se convierte la primera letra en mayuscula y el resto sigue igual
    if resultado[-1] != ".": #si no termina con punto, entonces
       resultado = resultado + "." #le agrego el punto
       return resultado #devuelvo el resultado corregido
print (corregido("cadena corregida"))

# Martu: Bien! Como TODO, manejá tammbién casos de cadenas vacías y cadenas que ya tengan (uno o varios) punto final :).