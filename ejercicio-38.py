"""Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica.
Reglas:
        0 - 69: insuficiente
        70 - 79: bien
        80 - 89: muy bien
        90 - 100: excelente """
def evaluar_alumno():
    try:
        # 1. Solicitamos la nota al usuario
        nota = float(input("Introduce la calificación numérica (0-100): "))

        # 2. Validamos que el número esté en el rango correcto
        if nota < 0 or nota > 100:
            print("Error: La calificación debe estar entre 0 y 100.")
            return

        # 3. Determinamos la calificación en texto
        if nota >= 90:
            resultado = "excelente"
        elif nota >= 80:
            resultado = "muy bien"
        elif nota >= 70:
            resultado = "bien"
        else:
            resultado = "insuficiente"

        # 4. Mostramos el resultado
        print(f"Tu calificación de {nota} equivale a: {resultado.upper()}")

    except ValueError:
        print("Error: Por favor, introduce un número válido.")


evaluar_alumno()
