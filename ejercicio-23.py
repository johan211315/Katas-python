#Concatena una lista de palabras. Usa la función reduce().

from functools import reduce

# 1. Nuestra lista de palabras
palabras = ["Python", "es", "realmente", "genial"]

# 2. Usamos reduce con una lambda que sume los textos
# En Python, sumar strings los pega (concatena)
# Añadimos un espacio " " entre ellas para que no queden pegadas
frase_unida = reduce(lambda acumulado, siguiente: acumulado + " " + siguiente, palabras)

# 3. Mostramos el resultado
print("Lista original:", palabras)
print("Resultado final:", frase_unida)
