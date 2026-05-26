from fastapi import FastAPI
from inventory_manager import load_inventory, filter_windows_servers, filter_low_ram
from log_parser import parse_auth_log, count_failed_ips
import os
import redis

app = FastAPI(title="SYS-Toolkit API", version="1.0.0")

DATA_FILE = "/app/data/entries.txt"

# Conexión a Redis desde variable de entorno
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD", "")
redis_client = redis.Redis(
    host="redis",
    port=6379,
    password=REDIS_PASSWORD,
    decode_responses=True
)

@app.get("/")
def status():
    return {"status": "ok", "message": "SYS-Toolkit API v1.1 funcionando"}

@app.get("/inventory")
def get_inventory():
    df = load_inventory("inventory.csv")
    if df.empty:
        return {"error": "No se encontró el inventario"}
    return {
        "total": len(df),
        "windows_servers": len(filter_windows_servers(df)),
        "low_ram_servers": len(filter_low_ram(df)),
    }

@app.get("/logs")
def get_logs():
    lines = parse_auth_log("auth.log")
    ips = count_failed_ips(lines)
    return {
        "total_failed_attempts": sum(ips.values()),
        "unique_ips": len(ips),
        "top_attackers": sorted(ips.items(), key=lambda x: x[1], reverse=True)[:5]
    }

@app.post("/entries")
def add_entry(entry: str):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "a") as f:
        f.write(entry + "\n")
    return {"message": f"Entrada guardada: {entry}"}

@app.get("/entries")
def get_entries():
    if not os.path.exists(DATA_FILE):
        return {"entries": []}
    with open(DATA_FILE, "r") as f:
        entries = f.readlines()
    return {"entries": [e.strip() for e in entries]}

@app.post("/suspicious-ip")
def report_suspicious_ip(ip: str):
    try:
        redis_client.sadd("suspicious_ips", ip)
        return {"message": f"IP {ip} reportada como sospechosa"}
    except Exception as e:
        return {"error": str(e)}

@app.get("/suspicious-ips")
def get_suspicious_ips():
    try:
        ips = redis_client.smembers("suspicious_ips")
        return {"suspicious_ips": list(ips)}
    except Exception as e:
        return {"error": str(e)}