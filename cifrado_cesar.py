# Función para cifrar un texto usando el cifrado César
def cifrar_cesar(texto, clave):
    """
    Cifra un mensaje usando el cifrado César.
    :param texto: Texto a cifrar.
    :param clave: Número de posiciones para desplazar las letras.
    :return: Texto cifrado.
    """
    resultado = ""
    for char in texto:
        if char.isalpha():  # Solo cifrar letras
            desplazamiento = 65 if char.isupper() else 97
            resultado += chr((ord(char) + clave - desplazamiento) % 26 + desplazamiento)
        else:
            resultado += char  # No ciframos caracteres no alfabéticos
    return resultado

# Función para descifrar un texto cifrado con el cifrado César
def descifrar_cesar(texto, clave):
    """
    Descifra un mensaje usando el cifrado César.
    :param texto: Texto a descifrar.\
    :param clave: Número de posiciones para desplazar las letras.
    :return: Texto descifrado.
    """
    return cifrar_cesar(texto, -clave)  # Invertir la clave para descifrar


# Función para realizar un ataque de fuerza bruta sobre un mensaje cifrado
def ataque_fuerza_bruta(texto_cifrado):
    """
    Realiza un ataque de fuerza bruta para descifrar un mensaje cifrado con César.
    :param texto_cifrado: Texto cifrado a intentar descifrar.
    :return: Todos los posibles descifrados con diferentes claves.
    """
    for i in range(26):\
        print(f"Clave {i}: {descifrar_cesar(texto_cifrado, i)}")


# Ejemplo de uso:
nombre = "Alejandro"  # Cambia tu nombre para probar
frase = "¡Este es un mensaje secreto!"  # Cambia la frase para probar
clave = 3  # Define una clave de ejemplo

cifrado = cifrar_cesar(nombre, clave)
print(f"Texto cifrado: {cifrado}")
descifrado = descifrar_cesar(cifrado, clave)
print(f"Texto descifrado: {descifrado}")

cifrado = cifrar_cesar(frase, clave)
print(f"Texto cifrado: {cifrado}")
descifrado = descifrar_cesar(cifrado, clave)
print(f"Texto descifrado: {descifrado}")


# Ataque 

# Ejemplo de uso:
texto_cifrado = cifrar_cesar("Karen", 3)
print("Intentando descifrar el texto cifrado:")
ataque_fuerza_bruta(texto_cifrado)