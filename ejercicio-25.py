#Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contar_caracteres(texto):
    # La función len() devuelve el tamaño de cualquier cadena
    resultado = len(texto)
    return resultado


frase = "Hola Mundo"
print(f"La frase tiene {contar_caracteres(frase)} caracteres.")

