# Función para cifrar con el cifrado Vigenère
def cifrar_vigenere(texto, clave):
    """
    Cifra un mensaje usando el cifrado Vigenère.
    :param texto: Texto a cifrar.
    :param clave: Clave alfabética para cifrado.
    :return: Texto cifrado.
    """
    resultado = ""
    clave = (clave * (len(texto) // len(clave) + 1))[:len(texto)]  # Repite la clave hasta el tamaño del texto

    for t, k in zip(texto, clave):
        if t.isalpha():  # Solo cifrar letras
            desplazamiento = 65 if t.isupper() else 97
            resultado += chr((ord(t) + ord(k.lower()) - 2 * 97) % 26 + desplazamiento)
        else:
            resultado += t  # No ciframos caracteres no alfabéticos
    return resultado

# Función para descifrar con el cifrado Vigenère\\
def descifrar_vigenere(texto, clave):
    """
    Descifra un mensaje usando el cifrado Vigenère.
    :param texto: Texto a descifrar.\\
    :param clave: Clave alfabética para descifrado.5
    :return: Texto descifrado.
    """
    resultado = ""
    clave = (clave * (len(texto) // len(clave) + 1))[:len(texto)]  # Repite la clave hasta el tamaño del texto

    for t, k in zip(texto, clave):
        if t.isalpha():  # Solo descifrar letras
            desplazamiento = 65 if t.isupper() else 97
            resultado += chr((ord(t) - ord(k.lower()) + 26) % 26 + desplazamiento)
        else:
            resultado += t  # No desciframos caracteres no alfabéticos
    return resultado

# Ejemplo de uso:
mensaje = "Este es un mensaje secreto"
clave_vigenere = "clave"
cifrado_vigenere = cifrar_vigenere(mensaje, clave_vigenere)
print(f"Texto cifrado con Vigenère: {cifrado_vigenere}")
descifrado_vigenere = descifrar_vigenere(cifrado_vigenere, clave_vigenere)
print(f"Texto descifrado con Vigenère: {descifrado_vigenere}")