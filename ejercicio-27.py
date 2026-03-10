#Crea una función que calcule el promedio de una lista de números.

def calcular_promedio(lista_numeros):
    # 1. Comprobamos que la lista no esté vacía para evitar errores
    if len(lista_numeros) == 0:
        return 0
    
    # 2. Sumamos todos los valores de la lista
    suma_total = sum(lista_numeros)
    
    # 3. Contamos cuántos números hay
    cantidad = len(lista_numeros)
    
    # 4. Calculamos el promedio
    promedio = suma_total / cantidad
    
    return promedio


mis_notas = [8, 10, 6, 9, 7]
resultado = calcular_promedio(mis_notas)

print(f"El promedio es: {resultado}")
