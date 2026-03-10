#Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.

def contar_frecuencias(cadena):
    frecuencias = {}

    for caracter in cadena:
        # Ignoramos los espacios
        if caracter == " ":
            continue

        # Convertir a minúsculas
        caracter = caracter.lower()

        # Lógica del diccionario
        if caracter in frecuencias:
            frecuencias[caracter] += 1
        else:
            frecuencias[caracter] = 1

    return frecuencias

# Ejemplo de uso:
texto = "Python es genial"
resultado = contar_frecuencias(texto)
print(resultado)