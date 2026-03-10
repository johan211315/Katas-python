#Crea una función lambda que sume 3 a cada número de una lista dada.

# 1. Nuestra lista original de números
numeros = [10, 20, 30, 40, 50]

# 2. Usamos map() con la función lambda
# "Para cada x, haz x + 3"
resultado_map = map(lambda x: x + 3, numeros)

# 3. Convertimos el resultado a una lista para poder verlo
lista_final = list(resultado_map)

print("Lista original:", numeros)
print("Lista con +3:", lista_final)