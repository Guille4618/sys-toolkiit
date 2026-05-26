# Teoría de Docker

## Máquina Virtual vs Contenedor

Una **máquina virtual** emula hardware completo e incluye su propio sistema
operativo. Consume muchos recursos y tarda minutos en arrancar.

Un **contenedor Docker** comparte el kernel del sistema operativo host pero
aísla procesos, red y sistema de archivos. Arranca en segundos y consume
muchos menos recursos.

### ¿Qué comparte el contenedor con el host?
- El kernel del sistema operativo
- Los drivers de hardware
- Los recursos físicos (CPU, RAM, disco)

### ¿Qué aísla?
- Procesos (cada contenedor tiene su propio PID namespace)
- Red (interfaz de red virtual propia)
- Sistema de archivos (capas de solo lectura + capa de escritura)
- Variables de entorno

## Conceptos clave

- **Imagen**: plantilla de solo lectura con el sistema de archivos y configuración
- **Contenedor**: instancia en ejecución de una imagen
- **Dockerfile**: archivo de texto con instrucciones para construir una imagen
- **Docker Hub**: registro público de imágenes
- **Capa**: cada instrucción del Dockerfile genera una capa inmutable
- **Registro**: servidor que almacena y distribuye imágenes Docker

## Ciclo de vida de un contenedor

1. **Creado**: el contenedor existe pero no está en ejecución
2. **En ejecución**: el proceso principal está activo
3. **Pausado**: los procesos están suspendidos en memoria
4. **Detenido**: el proceso principal ha terminado
5. **Eliminado**: el contenedor es borrado permanentemente

⚠️ Cuando un contenedor se elimina, todos los datos escritos dentro
de él se pierden. Para persistir datos se usan **volúmenes**.

## Arquitectura Docker

┌─────────────────────────────────────┐
│           Sistema Host               │
│  ┌───────────────────────────────┐  │
│  │        Docker Engine          │  │
│  │  ┌──────────┐ ┌──────────┐   │  │
│  │  │Contenedor│ │Contenedor│   │  │
│  │  │    A     │ │    B     │   │  │
│  │  └──────────┘ └──────────┘   │  │
│  └───────────────────────────────┘  │
│           Kernel del Host            │
└─────────────────────────────────────┘

Todos los contenedores comparten el mismo kernel del host pero están
completamente aislados entre sí.

## Sistema de capas de Docker

Cada instrucción del Dockerfile genera una capa inmutable que se almacena
en caché. Si una capa no cambia, Docker la reutiliza en el siguiente build,
acelerando el proceso enormemente.

**Por eso el orden importa**: las instrucciones que cambian menos frecuentemente
deben ir primero. Por ejemplo, copiar el requirements.txt e instalar dependencias
ANTES de copiar el código, así si solo cambia el código las dependencias
no se reinstalan.

## Instrucciones Dockerfile

- **FROM**: imagen base sobre la que construimos
- **WORKDIR**: directorio de trabajo dentro del contenedor
- **COPY**: copia archivos del host al contenedor
- **ADD**: como COPY pero acepta URLs y descomprime tar
- **RUN**: ejecuta comandos durante el build
- **ENV**: define variables de entorno
- **EXPOSE**: documenta el puerto que usa el contenedor
- **CMD**: comando por defecto al arrancar el contenedor
- **ENTRYPOINT**: comando principal que no se puede sobreescribir fácilmente
- **ARG**: variable solo disponible durante el build

## CMD vs ENTRYPOINT

- **CMD** puede sobreescribirse al hacer `docker run imagen otro-comando`
- **ENTRYPOINT** define el ejecutable principal; CMD actúa como argumentos por defecto

## Imagen Alpine

Alpine es una distribución Linux minimalista de solo 5MB frente a los
200MB+ de Ubuntu o Debian. Se prefiere en Docker porque reduce el tamaño
de las imágenes, la superficie de ataque y el tiempo de descarga.

## .dockerignore

El archivo .dockerignore excluye archivos del contexto de build de Docker.
Es importante por estas razones:

- **venv/**: no lo necesitamos, Docker instala las dependencias desde requirements.txt
- **__pycache__/**: archivos compilados de Python, innecesarios en producción
- ***.pyc / *.pyo**: bytecode de Python, se regenera automáticamente
- **.pytest_cache/**: archivos de testing, no van en producción
- ***.xlsx**: archivos generados, no forman parte del código
- **.env**: contiene secretos, NUNCA debe subirse a una imagen


## Redes en Docker

### Tipos de red nativos

- **bridge**: red privada virtual por defecto. Los contenedores se comunican
  entre sí por nombre. Se usa para la mayoría de aplicaciones.
  
- **host**: el contenedor comparte directamente la red del host.
  Sin aislamiento de red. Se usa cuando se necesita máximo rendimiento
  de red o acceso directo a interfaces del host.
  
- **none**: el contenedor no tiene ninguna interfaz de red.
  Se usa para tareas de procesamiento que no necesitan red.

### Service Discovery en Docker Compose

Docker Compose crea automáticamente una red bridge para todos los servicios
del mismo archivo. Cada servicio es accesible por su nombre como hostname.
Por ejemplo, si hay un servicio llamado "redis", los demás pueden conectarse
a él usando simplemente "redis" como hostname.

### Puerto publicado vs puerto expuesto internamente

- **Puerto publicado** (-p 8000:8000): accesible desde fuera del host.
  Cualquier persona con acceso al host puede conectarse.
  
- **Puerto expuesto internamente** (EXPOSE en Dockerfile): solo accesible
  desde otros contenedores en la misma red Docker. Más seguro para
  servicios internos como bases de datos.

  ## Variables de entorno y secretos

Las variables de entorno permiten configurar la aplicación sin hardcodear
valores sensibles en el código.

- **.env**: contiene los valores reales. NUNCA se sube a GitHub.
- **.env.example**: plantilla con los nombres de las variables sin valores.
  Se sube a GitHub para que otros sepan qué variables necesitan configurar.

### ¿Por qué nunca incluir secretos en Dockerfile o Compose?

Si incluyes una contraseña en texto plano en el Dockerfile, quedará grabada
en cada capa de la imagen y en el historial de Git para siempre.
Cualquiera con acceso al repositorio o a la imagen podría extraerla.

## NGINX como proxy inverso

### ¿Qué es un proxy inverso?

Un proxy inverso se sitúa delante de los servidores de aplicación y recibe
todas las peticiones externas. Las redirige al servicio interno correspondiente
y devuelve la respuesta al cliente.

Un **proxy directo** actúa en nombre del cliente (como una VPN).
Un **proxy inverso** actúa en nombre del servidor.

### ¿Por qué usar NGINX delante de una aplicación?

- **Gestión SSL**: termina el cifrado HTTPS, el backend recibe tráfico HTTP simple
- **Rate limiting**: limita peticiones por IP para evitar ataques de fuerza bruta
- **Caché**: sirve contenido estático sin tocar el backend
- **Load balancing**: distribuye tráfico entre múltiples instancias del backend
- **Seguridad**: oculta la tecnología y puertos internos del backend

### Conceptos clave de NGINX

- **upstream**: bloque que define el grupo de servidores backend
- **server block**: equivalente a un VirtualHost, define cómo responde NGINX
  a peticiones de un dominio o puerto concreto

### NGINX vs Apache bajo carga

NGINX usa un modelo asíncrono basado en eventos con un solo proceso por CPU.
Apache usa un modelo basado en hilos o procesos por conexión.
Bajo miles de conexiones simultáneas, NGINX consume mucha menos memoria
y mantiene mejor rendimiento que Apache.