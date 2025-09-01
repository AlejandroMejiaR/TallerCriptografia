from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

# Generación de claves RSA
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

# Firma de mensaje
def firmar_mensaje(mensaje):
    return private_key.sign(
        mensaje.encode(),
        padding.PKCS1v15(),
        hashes.SHA256()
    )

# Verificación de firma
def verificar_firma(mensaje, firma):
    try:
        public_key.verify(
            firma,
            mensaje.encode(),
            padding.PKCS1v15(),
            hashes.SHA256()
        )
        return True
    except Exception:
        return False

# Ejemplo de uso
mensaje_firma = "Este es un mensaje para firmar"
firma = firmar_mensaje(mensaje_firma)
print(f"Firma: {firma}")

# Verificación
es_valida = verificar_firma(mensaje_firma, firma)
print(f"La firma es válida: {es_valida}")