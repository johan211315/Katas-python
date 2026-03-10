#Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().

numeros = [1, 5, 10, 15]

# Usamos una función lambda para duplicar cada valor
dobles = list(map(lambda x: x * 2, numeros))

print(dobles) # Resultado: [2, 10, 20, 30]