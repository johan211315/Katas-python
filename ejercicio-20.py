#Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().

# 1. Creamos una lista mezclada con números (int) y textos (string)
lista_mezclada = [10, "Hola", 5, "Python", 100, "Mundo", 42]

# 2. Definimos nuestra función de filtrado
def es_entero(elemento):
    # isinstance devuelve True si el elemento es del tipo que le pedimos (int)
    return isinstance(elemento, int)

# 3. Aplicamos el filtro
filtro_enteros = filter(es_entero, lista_mezclada)

# 4. Convertimos a lista para ver el resultado
solo_numeros = list(filtro_enteros)

print("Lista original:", lista_mezclada)
print("Solo números enteros:", solo_numeros)
