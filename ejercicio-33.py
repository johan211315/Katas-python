#Crea una función lambda que sume elementos correspondientes de dos listas dadas.

# 1. Definimos las dos listas
lista_a = [1, 2, 3, 4]
lista_b = [10, 20, 30, 40]

# 2. Usamos map() con una lambda de dos parámetros (x, y)
# zip(lista_a, lista_b) crea parejas: (1, 10), (2, 20), etc.
resultado_suma = map(lambda x, y: x + y, lista_a, lista_b)

# 3. Convertimos a lista para ver el resultado
lista_final = list(resultado_suma)

print(f"Lista A: {lista_a}")
print(f"Lista B: {lista_b}")
print(f"Resultado: {lista_final}")
