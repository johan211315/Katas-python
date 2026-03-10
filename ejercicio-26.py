#Crea una función lambda que calcule el resto de la división entre dos números dados.

# 1. Definimos la función lambda con dos parámetros (a y b)
# "Dados a y b, calcula el resto de dividir a entre b"
calcular_resto = lambda a, b: a % b

# 2. Probamos la función con dos números
# Por ejemplo: 10 dividido entre 3 es 3 y sobra 1
num1 = 10
num2 = 3

resultado = calcular_resto(num1, num2)

print(f"El resto de dividir {num1} entre {num2} es: {resultado}")