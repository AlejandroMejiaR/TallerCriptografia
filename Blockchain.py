import hashlib  # Librería que permite generar funciones hash (SHA-256 en este caso)
import time     # Librería para obtener el tiempo actual, usado para el timestamp del bloque

# Clase para representar un bloque de la cadena de bloques
class Bloque:
    def __init__(self, datos, prev_hash=''):
        """
        Constructor de la clase Bloque.
        :param datos: La información que queremos almacenar en el bloque.
        :param prev_hash: Hash del bloque anterior en la cadena. Por defecto vacío si es el primer bloque.
        """
        self.timestamp = time.time()   # Guarda la hora exacta de creación del bloque
        self.datos = datos             # Guarda los datos del bloque (puede ser cualquier información)
        self.prev_hash = prev_hash     # Guarda el hash del bloque anterior, enlazando la cadena
        self.hash = self.calcular_hash()  # Calcula el hash único de este bloque (autenticidad e integridad)

    def calcular_hash(self):
        """\
        Calcula el hash del bloque usando SHA-256 combinando:
        - timestamp
        - datos
        - hash del bloque anterior
        Esto garantiza que cualquier cambio en el bloque cambia su hash.
        :return: Hash del bloque en formato hexadecimal
        """
        contenido = f"{self.timestamp}{self.datos}{self.prev_hash}".encode()  # Concatenar todo en bytes
        return hashlib.sha256(contenido).hexdigest()  # Generar hash SHA-256 y devolverlo como hexadecimal

# Crear la "cadena de bloques" inicial con un primer bloque
bloques = [Bloque("Bloque inicial")]  # Primer bloque (bloque génesis) sin bloque anterior

# Añadir bloques adicionales a la cadena
for i in range(5):
    # Cada nuevo bloque recibe como prev_hash el hash del bloque anterior
    bloques.append(Bloque(f"Bloque {i+1}", prev_hash=bloques[i].hash))

# Mostrar los hashes de todos los bloques en la cadena
for bloque in bloques:
    print(f"Hash del bloque: {bloque.hash}")

# Función para validar la integridad de toda la cadena de bloques
def validar_cadena(cadena):
    """
    Recorre la cadena de bloques y verifica que:
    - El hash previo de cada bloque coincide con el hash calculado del bloque anterior.
    Esto permite detectar si algún bloque ha sido modificado.
    :param cadena: Lista de bloques
    :return: True si la cadena es válida, False si algún bloque ha sido alterado
    """
    for i in range(1, len(cadena)):
        if cadena[i].prev_hash != cadena[i-1].hash:
            # Si el hash anterior no coincide, la cadena está rota (bloque modificado)
            return False
    return True  # Todos los hashes coinciden, la cadena es válida


"""
# Simular modificación de un bloque
bloques[2].datos = "Bloque modificado"
bloques[2].hash = bloques[2].calcular_hash()  # Actualizamos su hash después de modificar datos

# Validar la cadena de nuevo
es_valida = validar_cadena(bloq\ues)
print(f"La cadena después de modificar un bloque es válida: {es_valida}")
"""


# Validar la cadena completa
es_valida = validar_cadena(bloques)
print(f"La cadena de bloques es válida: {es_valida}")