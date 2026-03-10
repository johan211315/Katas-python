#Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.

# 1. Usamos un bloque "try" para la parte que puede fallar
try:
    # Pedimos los datos y los convertimos a número decimal (float)
    numero1 = float(input("Introduce el primer numero: "))
    numero2 = float(input("Introduce el segundo numero: "))
    
    # Intentamos la división
    resultado = numero1 / numero2
    
    # Si todo sale bien, mostramos el éxito
    print("¡División exitosa!")
    print("El resultado es:", resultado)

# 2. Manejamos el error si el usuario escribe letras en lugar de números
except ValueError:
    print("Error: No has introducido un número válido. Por favor, usa solo dígitos.")

# 3. Manejamos el error matemático de dividir por cero
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")

# 4. Mensaje final que se muestra pase lo que pase (opcional)
print("Fin del programa.")