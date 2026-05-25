import pytest
from log_parser import parse_auth_log, count_failed_ips

# Líneas de log de prueba
SAMPLE_LINES = [
    "May 24 06:23:11 server sshd[1234]: Failed password for root from 192.168.1.100 port 22 ssh2",
    "May 24 06:23:15 server sshd[1234]: Failed password for root from 192.168.1.100 port 22 ssh2",
    "May 24 06:23:20 server sshd[1235]: Failed password for admin from 45.33.32.156 port 22 ssh2",
    "May 24 06:25:11 server sshd[1237]: Failed password for root from 45.33.32.156 port 22 ssh2",
    "May 24 06:25:45 server sshd[1238]: Failed password for ubuntu from 103.99.0.122 port 22 ssh2",
]

def test_count_failed_ips_counts_correctly() -> None:
    """Verifica que el conteo de IPs es correcto."""
    result = count_failed_ips(SAMPLE_LINES)
    assert result["192.168.1.100"] == 2
    assert result["45.33.32.156"] == 2
    assert result["103.99.0.122"] == 1

def test_count_failed_ips_unique() -> None:
    """Verifica que se detectan las IPs únicas correctamente."""
    result = count_failed_ips(SAMPLE_LINES)
    assert len(result) == 3

def test_count_failed_ips_empty() -> None:
    """Verifica que con lista vacía devuelve diccionario vacío."""
    result = count_failed_ips([])
    assert result == {}

def test_parse_auth_log_file_not_found() -> None:
    """Verifica que maneja correctamente un archivo inexistente."""
    result = parse_auth_log("archivo_inexistente.log")
    assert result == []