from os_utils import check_ping, check_disk_space
from log_parser import parse_auth_log, count_failed_ips
from threat_intel import get_ip_info

def show_menu() -> None:
    print("\n=============================")
    print("   SYS-TOOLKIT - Menú Principal")
    print("=============================")
    print("1. Comprobar ping a una IP")
    print("2. Comprobar espacio en disco")
    print("3. Analizar logs SSH")
    print("4. Geolocalizacion de IPs sospechosas")
    print("5. Salir")
    print("=============================")

def main() -> None:
    while True:
        show_menu()
        option: str = input("Elige una opción: ").strip()

        if option == "1":
            ip: str = input("Introduce la IP a hacer ping: ").strip()
            result: bool = check_ping(ip)
            if result:
                print(f"✅ {ip} responde correctamente")
            else:
                print(f"❌ {ip} no responde")

        elif option == "2":
            path: str = input("Introduce la ruta de la partición (ej: C:\\): ").strip()
            check_disk_space(path)

        elif option == "3":
            log_path: str = input("Introduce la ruta del archivo auth.log: ").strip()
            failed_ips: dict[str, int] = count_failed_ips(parse_auth_log(log_path))
            print("\n🔍 IPs con intentos fallidos:")
            for ip, count in sorted(failed_ips.items(), key=lambda x: x[1], reverse=True):
                print(f"  {ip}: {count} intentos")

        elif option == "4":
            ip: str = input("Introduce la IP a analizar: ").strip()
            get_ip_info(ip)

        elif option == "5":
            print("👋 Saliendo...")
            break

        else:
            print("⚠️ Opción no válida, intenta de nuevo")

if __name__ == "__main__":
    main()