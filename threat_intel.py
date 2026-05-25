import requests

def get_ip_info(ip: str) -> None:
    """Consulta ipinfo.io para obtener información de una IP."""
    try:
        response = requests.get(f"https://ipinfo.io/{ip}/json", timeout=5)
        response.raise_for_status()
        data: dict = response.json()

        country: str = data.get("country", "Desconocido")
        org: str = data.get("org", "Desconocido")
        city: str = data.get("city", "Desconocido")
        region: str = data.get("region", "Desconocido")

        print("\n" + "="*50)
        print(f"🌍 Información de IP: {ip}")
        print("="*50)
        print(f"  País:         {country}")
        print(f"  Ciudad:       {city}")
        print(f"  Región:       {region}")
        print(f"  Organización: {org}")
        print("="*50)

    except requests.exceptions.ConnectionError:
        print("❌ Error de conexión, comprueba tu red")
    except requests.exceptions.Timeout:
        print("❌ Timeout, la API no responde")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")