#Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

# Definimos nuestro error personalizado
class ErrorListaVacia(Exception):
    pass

def calcular_promedio(numeros):
    # Comprobamos si la lista está vacía usando len()
    if len(numeros) == 0:
        # Si está vacía, "lanzamos" nuestro error
        raise ErrorListaVacia("No se puede calcular el promedio de una lista sin numeros.")
    
    # Si tiene números, calculamos la suma y dividimos
    suma_total = sum(numeros)
    cantidad = len(numeros)
    promedio = suma_total / cantidad
    
    return promedio

# Ejemplo con una lista que fallará
mis_numeros = []

try:
    resultado = calcular_promedio(mis_numeros)
    print(f"El promedio es: {resultado}")

# Aquí atrapamos específicamente NUESTRO error
except ErrorListaVacia as mensaje:
    print(f"Atencion!: {mensaje}")

# Mensaje para confirmar que el programa sigue vivo
print("El programa ha terminado de forma segura.")