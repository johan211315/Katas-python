#Crea una función lambda que filtre los números impares de una lista dada.

# 1. Nuestra lista original de números
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 2. Usamos filter() con una función lambda
# La condición es: x % 2 != 0 (el resto de la división no es cero)
impares_filter = filter(lambda x: x % 2 != 0, numeros)

# 3. Convertimos el resultado a una lista para poder verlo
lista_impares = list(impares_filter)

print("Lista original:", numeros)
print("Números impares:", lista_impares)
# Resultado: [1, 3, 5, 7, 9]