#Escribe una función que calcule el factorial de un número de manera recursiva.

def calcular_factorial_simple(n):
    # Empezamos con el resultado en 1
    resultado = 1
    
    # Usamos un bucle que vaya desde el 1 hasta el número n
    # (n + 1 es porque Python no incluye el último número en range)
    for numero in range(1, n + 1):
        # Vamos multiplicando el resultado por cada número
        resultado = resultado * numero
        
    return resultado

# Prueba:
mi_numero = 5
print("El factorial es:")
print(calcular_factorial_simple(mi_numero))