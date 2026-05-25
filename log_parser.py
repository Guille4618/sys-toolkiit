def parse_auth_log(filepath: str) -> list[str]:
    """Lee el archivo auth.log y devuelve las líneas con fallos de login."""
    failed_lines: list[str] = []
    try:
        with open(filepath, "r") as f:
            for line in f:
                if "Failed password" in line:
                    failed_lines.append(line.strip())
    except FileNotFoundError:
        print(f"❌ Archivo no encontrado: {filepath}")
    return failed_lines

def count_failed_ips(lines: list[str]) -> dict[str, int]:
    """Cuenta los intentos fallidos por IP usando un diccionario."""
    ip_count: dict[str, int] = {}
    unique_ips: set[str] = set()

    for line in lines:
        parts = line.split()
        for i, part in enumerate(parts):
            if part == "from" and i + 1 < len(parts):
                ip = parts[i + 1]
                unique_ips.add(ip)
                ip_count[ip] = ip_count.get(ip, 0) + 1

    print(f"\n📊 IPs únicas detectadas: {len(unique_ips)}")
    return ip_count