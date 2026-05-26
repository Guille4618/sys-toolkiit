# 🐳 SYS-Toolkit Docker

Infraestructura dockerizada del toolkit de administración de sistemas.
Incluye una API FastAPI, Redis como caché y NGINX como proxy inverso.

## 🏗️ Arquitectura# 🐳 SYS-Toolkit Docker

Infraestructura dockerizada del toolkit de administración de sistemas.
Incluye una API FastAPI, Redis como caché y NGINX como proxy inverso.

## 🏗️ Arquitectura

## 📦 Servicios

| Servicio | Imagen | Puerto interno |
|---------|--------|---------------|
| proxy | nginx:alpine | 80 |
| backend | python:3.11-alpine | 8000 |
| redis | redis:7-alpine | 6379 |

## 🚀 Despliegue

### Requisitos
- Docker Desktop instalado
- Docker Compose v2

### Pasos

1. Clona el repositorio:
```bash
git clone https://github.com/Guille4618/sys-toolkit
cd sys-toolkit
```

2. Crea el archivo `.env` a partir del ejemplo:
```bash
cp .env.example .env
```

3. Edita `.env` con tu contraseña de Redis:
REDIS_PASSWORD=tu_password_seguro

4. Levanta la infraestructura:
```bash
docker compose up -d
```

5. Accede a la API en `http://localhost/docs`

## 📡 Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | / | Estado de la API |
| GET | /inventory | Resumen del inventario |
| GET | /logs | Análisis de logs SSH |
| POST | /entries | Guardar una entrada |
| GET | /entries | Listar entradas |
| POST | /suspicious-ip | Reportar IP sospechosa |
| GET | /suspicious-ips | Listar IPs sospechosas |

## 🔒 Seguridad

- El backend **no expone puertos** al exterior, solo NGINX
- Redis **no expone puertos** al exterior
- Las contraseñas se gestionan con variables de entorno
- NGINX tiene **rate limiting** de 10 peticiones/segundo por IP
- El archivo `.env` está en `.gitignore`

## 🛑 Comandos útiles

```bash
# Levantar
docker compose up -d

# Ver estado
docker compose ps

# Ver logs
docker compose logs -f backend

# Parar
docker compose down

# Limpiar todo
docker system prune -f
```

## 📁 Estructura del proyecto
sys-toolkit/
├── main.py                 # API FastAPI
├── os_utils.py             # Utilidades del sistema
├── log_parser.py           # Parser de logs SSH
├── network_models.py       # Modelos POO de red
├── threat_intel.py         # Integración API externa
├── generate_inventory.py   # Generador de inventario
├── inventory_manager.py    # Gestor de inventario con Pandas
├── test_toolkit.py         # Tests unitarios
├── requirements.txt        # Dependencias Python
├── Dockerfile              # Imagen Docker
├── docker-compose.yml      # Orquestación de servicios
├── .env.example            # Plantilla de variables de entorno
├── nginx/
│   └── nginx.conf          # Configuración NGINX
└── docs/
├── docker-teoria.md    # Documentación teórica Docker
└── python-sysadmin.md  # Documentación Python para ASIR