#Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.

def buscar_primer_duplicado(lista):
    # Creamos una lista vacía para guardar los elementos que ya revisamos
    vistos = []
    
    # Recorremos la lista que nos dieron elemento por elemento
    for elemento in lista:
        # Si el elemento ya está en nuestra lista de "vistos"...
        if elemento in vistos:
            # ¡Lo encontramos! Devolvemos este elemento inmediatamente
            return elemento
        
        # Si no estaba, lo añadimos a "vistos" y seguimos con el siguiente
        vistos.append(elemento)
    
    # Si el bucle termina y no encontramos nada, devolvemos un mensaje o None
    return "No hay duplicados"


lista1 = [1, 2, 3, 4, 2, 5]
lista2 = ["manzana", "pera", "pera", "manzana"]

print(f"En la lista 1, el primer duplicado es: {buscar_primer_duplicado(lista1)}")

print(f"En la lista 2, el primer duplicado es: {buscar_primer_duplicado(lista2)}")
