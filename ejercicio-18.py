#Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.

# 1. Creamos nuestra lista de diccionarios (nuestra base de datos)
estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Pedro", "edad": 22, "calificacion": 88},
    {"nombre": "Beatriz", "edad": 21, "calificacion": 90},
    {"nombre": "Carlos", "edad": 19, "calificacion": 82},
    {"nombre": "Dario", "edad": 23, "calificacion": 91}
]

# 2. Definimos la regla para el filtro
def es_sobresaliente(estudiante):
    # Accedemos al valor de la llave "calificacion" del diccionario
    if estudiante["calificacion"] >= 90:
        return True
    else:
        return False

# 3. Aplicamos el filtro
# filter usará la regla 'es_sobresaliente' con cada diccionario de la lista
resultado_filtrado = filter(es_sobresaliente, estudiantes)

# 4. Convertimos el resultado en una lista para poder verlo
estudiantes_top = list(resultado_filtrado)


print("Estudiantes con calificación mayor o igual a 90:")
for alumno in estudiantes_top:
    print(f"- {alumno['nombre']}: {alumno['calificacion']}")