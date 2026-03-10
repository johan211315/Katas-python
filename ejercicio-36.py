"""Crea una función llamada procesar_texto
Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra.
Código a seguir:
Crear una función contar_palabras que cuente el número de veces que aparece cada palabra en el texto y devuelva un diccionario.
Crear una función reemplazar_palabras para sustituir una palabra_original por una palabra_nueva en el texto y devolver el texto modificado.
Crear una función eliminar_palabra que elimine una palabra del texto y devuelva el texto sin ella.
Crear la función procesar_texto que reciba un texto, una opción ("contar", "reemplazar", "eliminar") y un número variable de argumentos según la opción elegida.
Caso de uso:
Verificar el funcionamiento completo de procesar_texto.
"""

# 1. Función para contar frecuencia de palabras
def contar_palabras(texto):
    palabras = texto.lower().split()
    frecuencia = {}
    for p in palabras:
        # Limpiamos signos de puntuación básicos
        p = p.strip(",.¡!¿?")
        frecuencia[p] = frecuencia.get(p, 0) + 1
    return frecuencia

# 2. Función para reemplazar palabras
def reemplazar_palabras(texto, original, nueva):
    return texto.replace(original, nueva)

# 3. Función para eliminar una palabra
def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    # Filtramos la lista para quitar la palabra exacta
    resultado = [p for p in palabras if p.strip(",.¡!¿?") != palabra]
    return " ".join(resultado)

# 4. Función Maestra: procesar_texto
def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    
    elif opcion == "reemplazar":
        # args[0] es la original, args[1] es la nueva
        return reemplazar_palabras(texto, args[0], args[1])
    
    elif opcion == "eliminar":
        # args[0] es la palabra a borrar
        return eliminar_palabra(texto, args[0])
    
    else:
        return "Opción no válida"


mi_texto = "Python es genial, Python es potente"

# a. Verificar conteo
print("Conteo:", procesar_texto(mi_texto, "contar"))

# b. Verificar reemplazo
# Pasamos 'genial' como original y 'asombroso' como nueva
texto_nuevo = procesar_texto(mi_texto, "reemplazar", "genial", "asombroso")
print("Reemplazo:", texto_nuevo)

# c. Verificar eliminación
# Pasamos 'potente' como la palabra a eliminar
texto_final = procesar_texto(mi_texto, "eliminar", "potente")
print("Eliminación:", texto_final)