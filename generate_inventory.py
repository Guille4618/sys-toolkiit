import csv
import random
from faker import Faker

fake = Faker()

DEPARTMENTS = ["IT", "RRHH", "Finanzas", "Marketing", "Operaciones", "Seguridad"]
OS_LIST = ["Windows Server 2019", "Windows Server 2022", "Ubuntu 22.04", "CentOS 7", "Debian 11"]
ROLES = ["Web Server", "Database", "File Server", "Mail Server", "Backup", "Monitoring"]

def generate_inventory(filename: str = "inventory.csv", rows: int = 1000) -> None:
    """Genera un inventario CSV con servidores ficticios."""
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["hostname", "ip", "os", "ram_gb", "department", "role"])

        for _ in range(rows):
            writer.writerow([
                fake.hostname(),
                fake.ipv4(),
                random.choice(OS_LIST),
                random.choice([2, 4, 8, 16, 32]),
                random.choice(DEPARTMENTS),
                random.choice(ROLES)
            ])

    print(f"✅ Inventario generado: {filename} con {rows} filas")

if __name__ == "__main__":
    generate_inventory()