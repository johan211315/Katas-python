#Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().

def filtrar_palabras_largas(frase, n):
    # 1. Convertimos la frase en una lista de palabras individuales
    palabras = frase.split()
    
    # 2. Definimos la regla de filtrado
    # Solo devolvemos True si el largo de la palabra es mayor que n
    def es_larga(palabra):
        return len(palabra) > n
    
    # 3. Aplicamos el filtro y convertimos a lista
    resultado = filter(es_larga, palabras)
    
    return list(resultado)


texto = "Python es un lenguaje de programación muy potente"
limite = 5

resultado_final = filtrar_palabras_largas(texto, limite)

print(f"Palabras con más de {limite} letras:")
print(resultado_final) 
