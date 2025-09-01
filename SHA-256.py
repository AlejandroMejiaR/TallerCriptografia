import hashlib

# Función para obtener el hash de un texto
def obtener_hash(texto):
    return hashlib.sha256(texto.encode()).hexdigest()


# Ejemplo de uso
texto = "Este es un mensaje importante"
hash_texto = obtener_hash(texto)
print(f"SHA-256: {hash_texto}")

texto = "Este se ha cambiado"
hash_texto = obtener_hash(texto)
print(f"SHA-256: {hash_texto}")
\


def comparar_hashes(archivo1, archivo2):
    hash1 = obtener_hash(archivo1)
    hash2 = obtener_hash(archivo2)
    if hash1 == hash2:
        print("Los archivos son idénticos.")
    else:
        print("Los archivos son diferentes.")

# Ejemplo de uso\
comparar_hashes("archivo1.txt", "archivo1.txt")