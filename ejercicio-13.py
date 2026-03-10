#Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().

# 1. Definimos la función que crea la tupla para un solo carácter
def crear_pareja(letra):
    # Devolvemos una tupla: (MAYÚSCULA, minúscula)
    return (letra.upper(), letra.lower())

# 2. Nuestro conjunto de caracteres (con algunas repetidas para probar)
caracteres_sueltos = ["a", "b", "A", "c", "b", "d"]

# 3. Eliminamos repetidos convirtiendo la lista a un set
# Nota: "a" y "A" se consideran diferentes. 
# Si quieres que "a" y "A" se traten como la misma letra, 
# deberías normalizar la lista primero.
caracteres_unicos = set(caracteres_sueltos)

# 4. Usamos map() para aplicar la función a cada carácter único
resultado_map = map(crear_pareja, caracteres_unicos)

# 5. Convertimos a lista para ver el resultado final
lista_final = list(resultado_map)

print("Caracteres únicos procesados:", caracteres_unicos)
print("Lista de tuplas:", lista_final)