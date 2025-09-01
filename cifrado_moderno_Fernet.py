from cryptography.fernet import Fernet

# Generación de una clave
clave = Fernet.generate_key()
fernet = Fernet(clave)

# Función para cifrar
def cifrar_fernet(texto):
    return fernet.encrypt(texto.encode())

# Función para descifrar
def descifrar_fernet(texto_cifrado):
    return fernet.decrypt(texto_cifrado).decode()

# Ejemplo de uso
mensaje = "Este es un mensaje secreto con Fernet"
mensaje_cifrado = cifrar_fernet(mensaje)
print(f"Mensaje cifrado: {mensaje_cifrado}")
mensaje_descifrado = descifrar_fernet(mensaje_cifrado)
print(f"Mensaje descifrado: {mensaje_descifrado}")