import hashlib
import hmac

# Función para generar HMAC con SHA-256
def generar_hmac(clave, mensaje):
    return hmac.new(clave.encode(), mensaje.encode(), hashlib.sha256).hexdigest()

# Función para verificar HMAC
def verificar_hmac(clave, mensaje, hmac_recibido):
    hmac_generado = generar_hmac(clave, mensaje)
    return hmac_recibido == hmac_generado

# Ejemplo de uso
clave_hmac = "clave_secreta"
clave_pirata = "clave_erronea"
mensaje_hmac = "Este es un mensaje con HMAC"
hmac_generado = generar_hmac(clave_hmac, mensaje_hmac)
print(f"HMAC generado: {hmac_generado}")
verificado = verificar_hmac(clave_pirata, mensaje_hmac, hmac_generado)
print(f"HMAC verificado: {verificado}")