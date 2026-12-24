#Dada una lista de mediciones de distancia realizadas por un robot, generar una nueva lista que contenga las 
# diferencias entre cada medición y la anterior.

mediciones = [15, 35, 10, 24, 20]
diferencias = [] #hace una lista de los resultados

for i in range(1, len(mediciones)): #empieza desde el 1 porque el primero no se puede medir con el anterior, porque no tiene anterior
    diferencias.append(mediciones[i] - mediciones[i-1]) #el .append lo ponemos para agregar los resultados a la nueva lista y el i-1 es para restar la medicion anterior

print(diferencias)  

# Martu: Bien!!