#Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.

def informar_momento_del_dia():
    try:
        # 1. Solicitamos la hora al usuario
        hora = int(input("Introduce la hora (en formato 0-23): "))

        # 2. Validamos que la hora sea correcta
        if hora < 0 or hora > 23:
            print("Error: Por favor, introduce una hora válida entre 0 y 23.")
            return

        # 3. Lógica para determinar el momento del día
        if 6 <= hora <= 12:
            print(f"A las {hora}:00 es de día. ¡Buenos días!")
        elif 13 <= hora <= 19:
            print(f"A las {hora}:00 es de tarde. ¡Buenas tardes!")
        else:
            # Si no es ninguna de las anteriores, es de noche (de 20 a 5)
            print(f"A las {hora}:00 es de noche. ¡Buenas noches!")

    except ValueError:
        print("Error: Debes introducir un número entero.")


informar_momento_del_dia()