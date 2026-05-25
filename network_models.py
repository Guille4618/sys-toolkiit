class NetworkDevice:
    """Clase base para dispositivos de red."""

    def __init__(self, hostname: str, ip: str, mac: str) -> None:
        self.hostname = hostname
        self.ip = ip
        self.mac = mac

    def audit_device(self) -> None:
        print(f"\n🔍 Auditando {self.hostname} ({self.ip})")

    def __str__(self) -> str:
        return f"{self.hostname} | IP: {self.ip} | MAC: {self.mac}"


class Router(NetworkDevice):
    """Clase para routers de red."""

    def __init__(self, hostname: str, ip: str, mac: str, model: str) -> None:
        super().__init__(hostname, ip, mac)
        self.model = model

    def audit_device(self) -> None:
        super().audit_device()
        print(f"   📡 Tipo: Router | Modelo: {self.model}")
        print("   ✅ Verificar: firewall activo")
        print("   ✅ Verificar: contraseña admin cambiada")
        print("   ✅ Verificar: firmware actualizado")


class Server(NetworkDevice):
    """Clase para servidores."""

    def __init__(self, hostname: str, ip: str, mac: str, os: str) -> None:
        super().__init__(hostname, ip, mac)
        self.os = os

    def audit_device(self) -> None:
        super().audit_device()
        print(f"   🖥️  Tipo: Server | OS: {self.os}")
        print("   ✅ Verificar: parches de seguridad aplicados")
        print("   ✅ Verificar: puertos innecesarios cerrados")
        print("   ✅ Verificar: logs de acceso revisados")