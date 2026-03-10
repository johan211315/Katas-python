#Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.

def es_anagrama(palabra1, palabra2):
    # 1. Convertimos todo a minúsculas para que 'A' sea igual a 'a'
    palabra1 = palabra1.lower()
    palabra2 = palabra2.lower()
    
    # 2. Si tienen diferente número de letras, es imposible que sean anagramas
    if len(palabra1) != len(palabra2):
        return False
    
    # 3. Ordenamos las letras de cada palabra
   
    lista_ordenada1 = sorted(palabra1)
    lista_ordenada2 = sorted(palabra2)
    
    # 4. Comparamos las dos listas ordenadas
    if lista_ordenada1 == lista_ordenada2:
        return True
    else:
        return False


print(es_anagrama("Roma", "Amor"))      
print(es_anagrama("Hola", "Lola"))      
print(es_anagrama("Frase", "Fresa"))    