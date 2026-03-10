#Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).

import math

def calcular_area(figura, datos):
    figura = figura.lower() # Convertimos a minúsculas para evitar errores
    
    if figura == "rectangulo":
        # Datos: (base, altura)
        base, altura = datos
        area = base * altura
        return f"El área del rectángulo es: {area}"
        
    elif figura == "circulo":
        # Datos: (radio,)
        radio = datos[0]
        area = math.pi * (radio ** 2)
        return f"El área del círculo es: {round(area, 2)}"
        
    elif figura == "triangulo":
        # Datos: (base, altura)
        base, altura = datos
        area = (base * altura) / 2
        return f"El área del triángulo es: {area}"
        
    else:
        return "Figura no reconocida. Intenta con 'rectangulo', 'circulo' o 'triangulo'."


# Rectángulo de 5x10
print(calcular_area("rectangulo", (5, 10)))

# Círculo con radio de 4
print(calcular_area("circulo", (4,)))

# Triángulo con base 6 y altura 8
print(calcular_area("triangulo", (6, 8)))