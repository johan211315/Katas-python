#Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.

def buscar_nombre():
    # 1. Pedimos los nombres al usuario
    print("Introduce los nombres de la lista (escribe 'fin' para terminar):")
    lista_nombres = []
    
    while True:
        entrada = input("> ")
        if entrada.lower() == "fin":
            break
        lista_nombres.append(entrada)

    # 2. Pedimos el nombre que queremos buscar
    objetivo = input("\n¿Qué nombre quieres buscar?: ")

    # 3. Lógica de búsqueda y manejo de errores
    try:
        if objetivo in lista_nombres:
            print(f"¡Éxito! El nombre '{objetivo}' fue encontrado en la lista.")
        else:
            # Si no está, lanzamos el error manualmente
            raise ValueError(f"El nombre '{objetivo}' no existe en la lista.")
            
    except ValueError as error:
        # Aquí capturamos el mensaje que pusimos en el 'raise'
        print(f"Error: {error}")


buscar_nombre()