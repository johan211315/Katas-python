#Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
def enmascarar_dato(variable):
    # 1. Convertimos lo que sea (número o texto) a cadena de texto (string)
    texto = str(variable)
    
    # 2. Si el texto es muy corto (4 caracteres o menos), no hace falta ocultar nada
    if len(texto) <= 4:
        return texto
    
    # 3. Calculamos cuántos caracteres debemos ocultar
    # Es el total menos los 4 que queremos ver
    cantidad_a_ocultar = len(texto) - 4
    
    # 4. Creamos la máscara repitiendo el símbolo '#'
    mascara = "#" * cantidad_a_ocultar
    
    # 5. Tomamos los últimos 4 caracteres usando "slicing" (rebanado)
    ultimos_cuatro = texto[-4:]
    
    # 6. Unimos la máscara con la parte visible
    return mascara + ultimos_cuatro

# Pruebas:
tarjeta = 1234567812345678
telefono = "912345678"

print(f"Tarjeta: {enmascarar_dato(tarjeta)}")   
print(f"Teléfono: {enmascarar_dato(telefono)}") 