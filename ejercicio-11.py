#Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.

# Definimos nuestro propio error para cuando la edad no tenga sentido
class EdadFueraDeRangoError(Exception):
    pass

try:
    # 1. Pedimos el dato y lo convertimos a número entero
    entrada = input("Por favor, introduce tu edad: ")
    edad = int(entrada)

    # 2. Comprobamos si la edad es lógica (entre 0 y 120)
    if edad < 0 or edad > 120:
        # Si no es lógica, lanzamos nuestro error personalizado
        raise EdadFueraDeRangoError("La edad debe estar entre 0 y 120 años.")

    # 3. Si todo va bien, mostramos la edad
    print(f"Gracias. Tu edad registrada es: {edad}")

# Este bloque se activa si el usuario escribe letras o símbolos
except ValueError:
    print("Error: No has introducido un número entero válido.")

# Este bloque se activa si la edad es un número pero está fuera de rango
except EdadFueraDeRangoError as mensaje:
    print(f"Error de rango: {mensaje}")

print("Fin del programa.")