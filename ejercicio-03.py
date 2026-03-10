#Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.

def filtrar_por_palabra(lista_palabras, objetivo):
 
    return [palabra for palabra in lista_palabras if objetivo in palabra]

# Prueba
palabras = ["manzana", "peramadura", "plátano", "limón"]
print(filtrar_por_palabra(palabras, "madura")) 