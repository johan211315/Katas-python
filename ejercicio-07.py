#Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().

# 1. Primero definimos qué queremos hacer con CADA tupla individual
def convertir_a_frase(tupla):
    # Una tupla es como una lista pequeña. Accedemos a sus partes:
    nombre = tupla[0]
    color = tupla[1]
    # Creamos el string (la frase)
    return nombre + " es de color " + color

# 2. Tenemos nuestra lista de tuplas original
lista_de_frutas = [("manzana", "roja"), ("pera", "verde"), ("platano", "amarillo")]

# 3. Usamos map() para aplicar nuestra función a toda la lista
# map(que_hacer, en_donde_hacerlo)
resultado_map = map(convertir_a_frase, lista_de_frutas)

# 4. Convertimos el resultado en una lista normal para poder verla
lista_final = list(resultado_map)

print(lista_final)

