import requests

# URLs de ejemplo
url_https = "https://www.google.com"   # HTTPS
url_http = "http://example.com"        # HTTP

def analizar_sitio(url):
    """
    Analiza un sitio web mostrando:
    - Estado de la petición
    - Encabezados
    - Seguridad del canal (HTTPS/HTTP)
    - Verificación de certificado SSL/TLS
    """
    print(f"\n--- Analizando {url} ---")
    
    try:
        # Verificamos certificado SSL/TLS automáticamente con verify=True
        response = requests.get(url, timeout=10, verify=True)

        # Mostrar estado de la respuesta
        print(f"Estado de la petición: {response.status_code}")

        # Mostrar los primeros encabezados
        print("\nEncabezados principales:")
        for key, value in list(response.headers.items())[:10]:
            print(f"  {key}: {value}")

        # Diferenciar HTTPS y HTTP
        if response.url.startswith("https://"):
            print("\n🔒 Canal cifrado con TLS/SSL")
            print("Verificando certificado SSL/TLS:")
            # La librería requests ya verifica el certificado
            print("  Certificado válido ✅")
            # Mostrar encabezados de seguridad adicionales
            hsts = response.headers.get("Strict-Transport-Security")
            if hsts:
                print(f"  HSTS activo: {hsts}")
            else:
                print("  HSTS no activo")
        else:
            print("\n⚠️ Canal NO cifrado (HTTP)")
            print("  No hay certificado SSL/TLS")
            print("  Información enviada podría ser interceptada")

    except requests.exceptions.SSLError as e:
        print("Error de certificado SSL/TLS:", e)
    except requests.exceptions.RequestException as e:
        print("Error en la petición:", e)

# Analizar ambos sitios
analizar_sitio(url_https)
analizar_sitio(url_http)
