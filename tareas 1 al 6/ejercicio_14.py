#Dadas dos listas con los nombres de los participantes de dos competencias, que pueden contener nombres repetidos, determinar:
#- Cuántas personas distintas participaron en total.
#- Cuántas participaron en ambas competencias.
#- Cuántas participaron en una sola competencia.

futbol=["luna","dani","enzo","iara"]
rescate=["juan","agustin","dani"]
set_futbol= set(futbol)
set_rescate=set(rescate)
total_distintas=len(set_futbol | set_rescate) # Unión
print ("en total participaron",total_distintas,"personas distintas")
duplicado=len(set_futbol & set_rescate) # Intersección
print ("los que participaron en ambas competencias fueron",duplicado,"personas")
una_competencia=len(set_futbol ^ set_rescate) # Diferencia simétrica
print ("en total participaron",una_competencia,"personas en solo una competencia")

# Martu: Bien!