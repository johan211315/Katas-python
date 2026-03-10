#Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.

def buscar_puesto_empleado(nombre_a_buscar, lista_empleados):
    # 1. Recorremos la lista de empleados
    for empleado in lista_empleados:
        # 2. Comparamos el nombre (usamos .lower() para evitar errores de mayúsculas)
        if empleado["nombre"].lower() == nombre_a_buscar.lower():
            # Si lo encontramos, devolvemos su puesto inmediatamente
            return f"{empleado['nombre']} trabaja como {empleado['puesto']}."
    
    # 3. Si el bucle termina y no encontramos nada, devolvemos el mensaje de error
    return "Esa persona no trabaja aquí."



# Nuestra "base de datos" de empleados
plantilla = [
    {"nombre": "Juan Pérez", "puesto": "Analista de Datos"},
    {"nombre": "María García", "puesto": "Desarrolladora Python"},
    {"nombre": "Luis López", "puesto": "Gerente de Proyectos"}
]


print(buscar_puesto_empleado("María García", plantilla))


print(buscar_puesto_empleado("Pedro Picapiedra", plantilla))