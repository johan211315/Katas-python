#Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().

from functools import reduce

# 1. Nuestra lista de números
numeros = [2, 3, 4, 5] 

# 2. Definimos la función lambda para multiplicar
# 'acc' es el acumulado y 'n' es el siguiente número
producto_total = reduce(lambda acc, n: acc * n, numeros)


print("Lista original:", numeros)
print("El producto de todos los números es:", producto_total)
