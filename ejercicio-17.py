#Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().

from functools import reduce

def lista_a_numero(digitos):
    # Definimos la función acumuladora
    # 'acumulado' es el número que vamos formando
    # 'siguiente' es el dígito que entra de la lista
    def acumulador(total, siguiente):
        return (total * 10) + siguiente

    # Aplicamos reduce(funcion, lista)
    resultado = reduce(acumulador, digitos)
    
    return resultado


mi_lista = [5, 7, 2]
numero_final = lista_a_numero(mi_lista)

print(f"La lista {mi_lista} corresponde al número: {numero_final}")
