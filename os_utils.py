import subprocess
import shutil

def check_ping(ip: str) -> bool:
    """Comprueba si una IP responde a ping."""
    try:
        result = subprocess.run(
            ["ping", "-n", "1", ip],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        return result.returncode == 0
    except Exception:
        return False

def check_disk_space(path: str) -> None:
    """Comprueba el espacio libre en disco y alerta si es menor al 20%."""
    try:
        total, used, free = shutil.disk_usage(path)
        percent_free: float = (free / total) * 100
        total_gb: float = total / (1024 ** 3)
        free_gb: float = free / (1024 ** 3)

        print(f"\n💾 Disco: {path}")
        print(f"   Total: {total_gb:.1f} GB")
        print(f"   Libre: {free_gb:.1f} GB ({percent_free:.1f}%)")

        if percent_free < 20:
            print(f"   ⚠️  ALERTA: Espacio libre menor al 20%!")
        else:
            print(f"   ✅ Espacio en disco correcto")
    except FileNotFoundError:
        print(f"❌ Ruta no encontrada: {path}")