#Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().

def filtrar_por_letra(lista_palabras, letra_buscada):
    # Definimos la regla de filtrado
    def empieza_con(palabra):
        # Comparamos la primera letra de la palabra con la letra buscada
        # Usamos .lower() para que 'A' sea igual a 'a'
        return palabra.lower().startswith(letra_buscada.lower())

    # Aplicamos filter y convertimos el resultado a una lista
    return list(filter(empieza_con, lista_palabras))

# Ejemplo de uso:
frutas = ["Manzana", "pera", "Melocotón", "Naranja", "mora"]
resultado = filtrar_por_letra(frutas, "m")

print(f"Palabras que empiezan por 'm': {resultado}")
