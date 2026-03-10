#Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map().

# 1. Definimos la "receta" para una sola palabra
def contar_letras(palabra):
    return len(palabra)

# 2. La frase que queremos analizar
frase = "Aprender Python es divertido"

# 3. Convertimos la frase en una lista de palabras
# .split() corta la frase cada vez que encuentra un espacio
palabras_sueltas = frase.split() 
# Esto nos da: ["Aprender", "Python", "es", "divertido"]

# 4. Usamos map() para aplicar la receta a cada palabra
resultado_map = map(contar_letras, palabras_sueltas)

# 5. Convertimos el resultado en una lista para poder verlo
lista_longitudes = list(resultado_map)

print("Frase original:", frase)
print("Longitud de cada palabra:", lista_longitudes)