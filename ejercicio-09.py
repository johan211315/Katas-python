#Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().

# 1. Definimos la lista de animales que no están permitidos
mascotas_prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]

# 2. Creamos la función que decide si una mascota es legal o no
def es_legal(nombre_mascota):
    # Si la mascota NO está en la lista de prohibidas, devolvemos True (pasa el filtro)
    if nombre_mascota not in mascotas_prohibidas:
        return True
    else:
        return False

# 3. Nuestra lista de mascotas de prueba
mis_mascotas = ["Perro", "Mapache", "Gato", "Oso", "Canario", "Tigre"]

# 4. Usamos filter(regla, lista_original)
# Esto aplicará la función 'es_legal' a cada nombre de la lista
resultado_filtrado = filter(es_legal, mis_mascotas)

# 5. Convertimos el resultado en una lista normal para verla
lista_legal = list(resultado_filtrado)

print("Mascotas permitidas:")
print(lista_legal)