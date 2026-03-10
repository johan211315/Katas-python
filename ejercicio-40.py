"""Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe:
    a. Solicitar al usuario el precio original de un artículo.
    b. Preguntar si tiene un cupón de descuento (respuesta sí o no).
    c. Si la respuesta es sí, solicitar el valor del cupón de descuento.
    d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero).
    e. Mostrar el precio final de la compra, considerando o no el descuento.
    f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.
"""

def calcular_compra():
    try:
        # a. Solicitar al usuario el precio original
        precio_original = float(input("Introduce el precio original del artículo: "))

        if precio_original <= 0:
            print("El precio debe ser un valor positivo.")
            return

        # b. Preguntar si tiene un cupón de descuento
        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

        precio_final = precio_original

        # f. Estructura de control de flujo
        if tiene_cupon == "sí" or tiene_cupon == "si":
            # c. Solicitar el valor del cupón
            valor_cupon = float(input("Introduce el valor del descuento (ej. 15 para 15%): "))

            # d. Validar y aplicar el descuento
            if valor_cupon > 0 and valor_cupon < 100:
                descuento = (precio_original * valor_cupon) / 100
                precio_final = precio_original - descuento
                print(f"\nDescuento del {valor_cupon}% aplicado correctamente.")
            elif valor_cupon >= 100:
                print("\nError: El descuento no puede ser del 100% o superior.")
            else:
                print("\nEl valor del cupón no es válido (debe ser mayor a cero).")
        
        elif tiene_cupon == "no":
            print("\nNo se ha aplicado ningún descuento.")
        

        # e. Mostrar el precio final
        print(f"El monto final de la compra es: {precio_final:.2f}€")

    except ValueError:
        print("Error: Por favor, introduce valores numéricos válidos.")

calcular_compra()