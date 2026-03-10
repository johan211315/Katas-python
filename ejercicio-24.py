#Calcula la diferencia total en los valores de una lista. Usa la función reduce().
from functools import reduce

# 1. Nuestra lista de números
numeros = [100, 50, 10, 5]

# 2. Usamos reduce con una función lambda que reste
# 'total' es lo que queda tras las restas anteriores
# 'siguiente' es el nuevo número a restar
diferencia_total = reduce(lambda total, siguiente: total - siguiente, numeros)

print("Lista original:", numeros)
print("La diferencia total es:", diferencia_total)
