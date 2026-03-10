"""Crea la clase Arbol
Define un árbol genérico con un tronco y ramas como atributos.
Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
Código a seguir:
Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
Implementar el método quitar_rama para eliminar una rama en una posición específica.
Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y sus longitudes.
Caso de uso:
        a. Crear un árbol.
        b. Hacer crecer el tronco una unidad.
        c. Añadir una nueva rama.
        d. Hacer crecer todas las ramas una unidad.
        e. Añadir dos nuevas ramas.
        f. Retirar la rama situada en la posición 2.
        g. Obtener información sobre el árbol."""


class Arbol:
    def __init__(self):
        # a. Inicializar tronco en 1 y lista de ramas vacía
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        # b. Aumentar longitud del tronco en una unidad
        self.tronco += 1

    def nueva_rama(self):
        # c. Agregar nueva rama de longitud 1
        self.ramas.append(1)

    def crecer_ramas(self):
        # d. Aumentar en una unidad todas las ramas existentes
        self.ramas = [longitud + 1 for longitud in self.ramas]

    def quitar_rama(self, posicion):
        # e. Eliminar rama en una posición específica
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print(f"Error: No existe una rama en la posición {posicion}.")

    def info_arbol(self):
        # f. Devolver información detallada
        info = (
            f"--- Estado del Árbol ---\n"
            f"Longitud del tronco: {self.tronco}\n"
            f"Número de ramas: {len(self.ramas)}\n"
            f"Longitudes de las ramas: {self.ramas}\n"
            f"------------------------"
        )
        return info


# a. Crear un árbol
mi_arbol = Arbol()

# b. Hacer crecer el tronco una unidad
mi_arbol.crecer_tronco()

# c. Añadir una nueva rama
mi_arbol.nueva_rama()

# d. Hacer crecer todas las ramas una unidad
mi_arbol.crecer_ramas()

# e. Añadir dos nuevas ramas
mi_arbol.nueva_rama()
mi_arbol.nueva_rama()

# f. Retirar la rama situada en la posición 2
# Nota: La posición 2 es el tercer elemento (índices 0, 1, 2)
mi_arbol.quitar_rama(2)

# g. Obtener información sobre el árbol
print(mi_arbol.info_arbol())