#Crea una función que calcule el cubo de un número dado mediante una función lambda.

# 1. Definimos la función lambda
# "Para un número x, devuelve x elevado a 3"
# El símbolo ** en Python significa "potencia"
calcular_cubo = lambda x: x ** 3


numero = 4
resultado = calcular_cubo(numero)

print(f"El cubo de {numero} es: {resultado}")
