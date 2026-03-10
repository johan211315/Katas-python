#Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().

def calcular_diferencia(lista1, lista2):
    # Restamos cada elemento de lista1 menos su pareja en lista2
    return list(map(lambda x, y: x - y, lista1, lista2))


l1 = [10, 20, 30]
l2 = [2, 5, 10]
print(calcular_diferencia(l1, l2)) 