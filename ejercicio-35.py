"""Crea la clase UsuarioBanco
Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente.
Métodos: retirar_dinero, transferir_dinero, agregar_dinero.
Código a seguir:
Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente.
Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible.
Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo.
Implementar agregar_dinero para aumentar el saldo del usuario.
Caso de uso:
        a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.
        b. Agregar 20 unidades al saldo de Bob.
        c. Transferir 80 unidades de Bob a Alicia.
        d. Retirar 50 unidades del saldo de Alicia.
"""
class UsuarioBanco:
    def __init__(self, nombre, saldo, tiene_cuenta_corriente):
        # Inicialización de atributos
        self.nombre = nombre
        self.saldo = saldo
        self.tiene_cuenta_corriente = tiene_cuenta_corriente

    def agregar_dinero(self, cantidad):
        """Aumenta el saldo del usuario."""
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Se han agregado {cantidad} a {self.nombre}. Saldo actual: {self.saldo}")
        else:
            print("La cantidad a agregar debe ser positiva.")

    def retirar_dinero(self, cantidad):
        """Sustrae dinero del saldo, lanza error si no hay fondos suficientes."""
        if cantidad > self.saldo:
            raise ValueError(f"Error: {self.nombre} no tiene saldo suficiente para retirar {cantidad}.")
        
        self.saldo -= cantidad
        print(f"{self.nombre} ha retirado {cantidad}. Saldo restante: {self.saldo}")

    def transferir_dinero(self, otro_usuario, cantidad):
        """
        Transfiere dinero DESDE otro_usuario hacia este usuario.
        Lanza error si el otro usuario no tiene fondos.
        """
        print(f"Intentando transferir {cantidad} desde {otro_usuario.nombre} a {self.nombre}...")
        
        # Intentamos retirar del otro usuario primero
        # Si el otro_usuario no tiene fondos, su método retirar_dinero lanzará el error
        otro_usuario.retirar_dinero(cantidad)
        
        # Si la línea anterior tiene éxito, sumamos el dinero a este usuario
        self.saldo += cantidad
        print(f"¡Transferencia exitosa! Nuevo saldo de {self.nombre}: {self.saldo}")



try:
    # a. Crear dos usuarios
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)

    # b. Agregar 20 unidades al saldo de Bob
    bob.agregar_dinero(20) # Nuevo saldo de Bob: 70

    # c. Transferir 80 unidades de Bob a Alicia
  
    alicia.transferir_dinero(bob, 80)

except ValueError as e:
    print(e)

# d. Retirar 50 unidades del saldo de Alicia (se ejecuta si no hay errores previos críticos)
try:
    alicia.retirar_dinero(50)
except ValueError as e:
    print(e)