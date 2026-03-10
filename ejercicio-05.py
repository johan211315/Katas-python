#Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.

def evaluar_rendimiento(notas, nota_aprobado=5):
    # Calculamos la media (Suma total / cantidad de elementos)
    if not notas: # Evitamos error si la lista está vacía
        return (0, "suspenso")
        
    media = sum(notas) / len(notas)
    
    # Determinamos el estado
    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"
        
    return (media, estado)

# Pruebas
mis_notas = [6, 7, 5, 8]
print(evaluar_rendimiento(mis_notas))          
print(evaluar_rendimiento(mis_notas, 7))       