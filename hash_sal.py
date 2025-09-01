import os
import hashlib

# -------------------------------
# Funciones de hashing y sal
# -------------------------------

def generar_sal():
    """
    Genera una sal aleatoria de 16 bytes y la convierte a hexadecimal.
    Esta sal es única por usuario y protege contra ataques de diccionario.
    """
    return os.urandom(16).hex()

def crear_hash_con_sal(password, sal):
    """
    Crea un hash SHA-256 de la contraseña combinada con la sal.
    """
    return hashlib.sha256((password + sal).encode()).hexdigest()

# -------------------------------
# Simulación de base de datos
# -------------------------------
usuarios = {}  # Diccionario para almacenar: {usuario: (hash, sal)}

# -------------------------------
# Registro de usuario
# -------------------------------
def registrar_usuario(nombre_usuario, password):
    print(f"\n--- Registrando usuario '{nombre_usuario}' ---")
    sal = generar_sal()  # Genera una sal aleatoria única para este usuario
    hash_seguro = crear_hash_con_sal(password, sal)
    usuarios[nombre_usuario] = (hash_seguro, sal)
    
    # Mostrar cómo se guarda internamente
    print(f"Contraseña original: {password}")
    print(f"Sal generada: {sal}")
    print(f"Hash guardado: {hash_seguro}")

# -------------------------------
# Inicio de sesión
# -------------------------------
def iniciar_sesion(nombre_usuario, password_ingresada):
    print(f"\n--- Intento de inicio de sesión para '{nombre_usuario}' ---")
    
    if nombre_usuario not in usuarios:
        print("Usuario no encontrado.")
        return False
    
    hash_almacenado, sal = usuarios[nombre_usuario]
    
    # Calcular hash de la contraseña ingresada usando la sal almacenada
    hash_ingresado = crear_hash_con_sal(password_ingresada, sal)
    
    # Mostrar pasos para ilustrar el proceso
    print(f"Contraseña ingresada: {password_ingresada}")
    print(f"Sal usada para verificar: {sal}")
    print(f"Hash calculado: {hash_ingresado}")
    print(f"Hash almacenado: {hash_almacenado}")
    
    if hash_ingresado == hash_almacenado:
        print("Inicio de sesión exitoso ✅")
        return True
    else:
        print("Contraseña incorrecta ❌")
        return False

# -------------------------------
# Ejemplo de uso
# -------------------------------

# Registro de usuarios
registrar_usuario("alice", "password123")
registrar_usuario("bob", "password123")  # Mismo password pero sal diferente

# Ver cómo los hashes son distintos por la sal
print("\n--- Comparación de hashes de usuarios con misma contraseña ---")
print(f"Alice hash: {usuarios['alice'][0]}")
print(f"Bob hash:   {usuarios['bob'][0]}")

# Inicio de sesión
iniciar_sesion("alice", "password123")          # ✅ Correcto
iniciar_sesion("alice", "contraseña_incorrecta") # ❌ Incorrecto
iniciar_sesion("bob", "password123")            # ✅ Correcto