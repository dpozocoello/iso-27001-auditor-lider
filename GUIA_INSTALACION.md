# Paquetes de Instalación - Sistema ISO 27001:2022

## Descripción

Paquetes de instalación completamente automatizados para desplegar el Sistema de Certificación ISO 27001:2022 Lead Auditor en:

- **Windows 10/11** (64-bit)
- **Ubuntu 24.04 LTS** (64-bit)

Cada instalador configura automáticamente todo lo necesario para tener el sistema funcionando en producción.

---

## 📦 Contenido del Paquete

```
ISO-27001-auditor-lider/
├── INSTALAR_WINDOWS.bat      # Instalador para Windows
├── instalar_ubuntu.sh         # Instalador para Ubuntu
├── GUIA_INSTALACION.md        # Esta guía
├── app/                       # Código fuente de la aplicación
├── database/                  # Scripts SQL
├── agregar_hasta_2000.py     # Generador de 2000 preguntas
├── run_production.py          # Servidor de producción
├── requirements_web.txt       # Dependencias Python
└── ...
```

---

## 🪟 INSTALACIÓN EN WINDOWS

### Requisitos Previos

- **Windows 10/11** (64-bit)
- **Conexión a Internet** (para descargar dependencias)
- **Privilegios de Administrador**
- **Espacio en disco:** ~2 GB

### Pasos de Instalación

#### 1. Descargar o Clonar el Repositorio

```powershell
# Descargar como ZIP y extraer, o clonar:
git clone [url-del-repositorio]
cd ISO-27001-auditor-lider
```

#### 2. Ejecutar como Administrador

**IMPORTANTE:** **Clic derecho** en `INSTALAR_WINDOWS.bat` → **Ejecutar como administrador**

#### 3. El Instalador Automáticamente:

✅ Instala **Chocolatey** (gestor de paquetes)  
✅ Instala **PostgreSQL 17** con password `postgres`  
✅ Instala **Python 3.12**  
✅ Crea base de datos `iso27001_certification`  
✅ Instala todas las dependencias Python  
✅ Inicializa la estructura de base de datos  
✅ Carga **2000+ preguntas** profesionales  
✅ Instala **NSSM** y configura servicio de Windows  
✅ Configura el **firewall**  
✅ Inicia el servicio automáticamente  

#### 4. Verificar Instalación

Al finalizar, el instalador abrirá automáticamente el navegador en:
```
http://localhost:5013
```

### Gestión del Servicio en Windows

```powershell
# Ver estado
nssm status ISO27001Portal

# Detener
nssm stop ISO27001Portal

# Iniciar
nssm start ISO27001Portal

# Reiniciar
nssm restart ISO27001Portal

# Ver en Servicios de Windows
services.msc
```

### Desinstalación en Windows

```powershell
# Detener y eliminar servicio
nssm stop ISO27001Portal
nssm remove ISO27001Portal confirm

# Desinstalar PostgreSQL y Python (opcional)
choco uninstall postgresql17 python -y
```

---

## 🐧 INSTALACIÓN EN UBUNTU 24.04

### Requisitos Previos

- **Ubuntu 24.04 LTS** (64-bit)
- **Conexión a Internet**
- **Privilegios sudo**
- **Espacio en disco:** ~1.5 GB

### Pasos de Instalación

#### 1. Descargar o Clonar el Repositorio

```bash
# Clonar repositorio
git clone [url-del-repositorio]
cd ISO-27001-auditor-lider
```

#### 2. Dar Permisos de Ejecución

```bash
chmod +x instalar_ubuntu.sh
```

#### 3. Ejecutar Instalador

```bash
sudo ./instalar_ubuntu.sh
```

**Nota:** Se pedirá password de sudo durante la instalación.

#### 4. El Instalador Automáticamente:

✅ Actualiza el sistema  
✅ Instala **PostgreSQL 17** desde repositorio oficial  
✅ Configura autenticación con password `postgres`  
✅ Instala **Python 3.12** y herramientas de desarrollo  
✅ Crea **entorno virtual** Python  
✅ Instala dependencias (incluyendo psycopg2)  
✅ Crea base de datos y estructura  
✅ Carga **2000+ preguntas** profesionales  
✅ Configura **servicio systemd** con inicio automático  
✅ Configura **firewall UFW**  
✅ Inicia el servicio  

#### 5. Verificar Instalación

```bash
# Ver estado del servicio
sudo systemctl status iso27001-portal

# Acceder al portal
firefox http://localhost:5013
```

### Gestión del Servicio en Ubuntu

```bash
# Ver estado
sudo systemctl status iso27001-portal

# Detener
sudo systemctl stop iso27001-portal

# Iniciar
sudo systemctl start iso27001-portal

# Reiniciar
sudo systemctl restart iso27001-portal

# Ver logs en tiempo real
sudo journalctl -u iso27001-portal -f

# Deshabilitar inicio automático
sudo systemctl disable iso27001-portal

# Habilitar inicio automático
sudo systemctl enable iso27001-portal
```

### Desinstalación en Ubuntu

```bash
# Detener y deshabilitar servicio
sudo systemctl stop iso27001-portal
sudo systemctl disable iso27001-portal
sudo rm /etc/systemd/system/iso27001-portal.service
sudo systemctl daemon-reload

# Eliminar base de datos (opcional)
sudo -u postgres dropdb iso27001_certification

# Desinstalar PostgreSQL (opcional)
sudo apt-get remove --purge postgresql-17 -y
```

---

## 🔐 Credenciales por Defecto

Ambos instaladores configuran las mismas credenciales:

### PostgreSQL
```
Usuario:  postgres
Password: postgres
Puerto:   5432
Base:     iso27001_certification
```

### Portal Web
```
Email:    admin@iso27001.com
Password: admin123
```

**⚠️ IMPORTANTE:** Cambiar estas credenciales en producción.

---

## 🌐 Acceso al Sistema

### Local (desde el mismo servidor)
```
http://localhost:5013
```

### Desde Otros Equipos en la Red

**Windows:**
```
http://[NOMBRE-PC]:5013
Ejemplo: http://PC-OFICINA:5013
```

**Ubuntu:**
```
http://[IP-DEL-SERVIDOR]:5013
Ejemplo: http://192.168.1.100:5013
```

Para encontrar la IP en Ubuntu:
```bash
hostname -I
```

---

## 📊 Verificar que Todo Está Funcionando

### 1. Verificar Base de Datos

**Windows (PowerShell):**
```powershell
$env:PGPASSWORD="postgres"
psql -U postgres -d iso27001_certification -c "SELECT COUNT(*) FROM banco_preguntas;"
# Debería mostrar: 2000+
```

**Ubuntu:**
```bash
PGPASSWORD=postgres psql -U postgres -d iso27001_certification -c "SELECT COUNT(*) FROM banco_preguntas;"
# Debería mostrar: 2000+
```

### 2. Verificar Servicio

**Windows:**
```powershell
nssm status ISO27001Portal
# Debe mostrar: SERVICE_RUNNING
```

**Ubuntu:**
```bash
systemctl is-active iso27001-portal
# Debe mostrar: active
```

### 3. Verificar Acceso Web

Abrir navegador en `http://localhost:5013`

Deberías ver la página de login del portal ISO 27001.

---

## 📝 Logs y Troubleshooting

### Windows

**Logs del servicio:**
```
logs\service_output.log
logs\service_error.log
```

**Ver en tiempo real:**
```powershell
Get-Content logs\service_output.log -Wait -Tail 50
```

### Ubuntu

**Logs del servicio:**
```bash
# Logs de systemd
sudo journalctl -u iso27001-portal -n 100

# Logs de la aplicación
tail -f logs/service_output.log
tail -f logs/service_error.log
```

### Problemas Comunes

#### "No se puede conectar a PostgreSQL"

**Verificar que PostgreSQL está corriendo:**

Windows:
```powershell
Get-Service postgresql*
```

Ubuntu:
```bash
sudo systemctl status postgresql
```

**Reiniciar PostgreSQL:**

Windows:
```powershell
Restart-Service postgresql*
```

Ubuntu:
```bash
sudo systemctl restart postgresql
```

#### "Puerto 5013 ya está en uso"

**Windows - Encontrar qué proceso usa el puerto:**
```powershell
netstat -ano | findstr :5013
taskkill /PID [PID-DEL-PROCESO] /F
```

**Ubuntu:**
```bash
sudo lsof -i :5013
sudo kill [PID-DEL-PROCESO]
```

#### "Error al cargar preguntas"

**Verificar conexión a base de datos:**
```python
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     print(db.engine.url)
```

**Regenerar preguntas:**

Windows:
```powershell
python agregar_hasta_2000.py
```

Ubuntu:
```bash
source venv/bin/activate
python agregar_hasta_2000.py
```

---

## 🔄 Actualización del Sistema

### Para Actualizar el Código

1. Detener el servicio
2. Actualizar archivos
3. Reiniciar el servicio

**Windows:**
```powershell
nssm stop ISO27001Portal
# ... actualizar archivos ...
nssm start ISO27001Portal
```

**Ubuntu:**
```bash
sudo systemctl stop iso27001-portal
# ... actualizar archivos ...
sudo systemctl start iso27001-portal
```

### Para Actualizar Base de Datos

```bash
# Hacer backup primero
pg_dump -U postgres iso27001_certification > backup.sql

# Aplicar migraciones
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
```

---

## 🚀 Configuración para Producción

### 1. Cambiar Credenciales

**PostgreSQL:**
```sql
ALTER USER postgres PASSWORD 'nueva_password_segura';
```

**Admin del Portal:**
Ingresar al portal, ir a Configuración > Cambiar Password

### 2. Configurar Firewall para Acceso Externo

**Windows:**
```powershell
# Permitir acceso desde red específica
netsh advfirewall firewall add rule name="ISO27001 Red Interna" dir=in action=allow protocol=TCP localport=5013 remoteip=192.168.1.0/24
```

**Ubuntu:**
```bash
# Permitir acceso desde red específica
sudo ufw allow from 192.168.1.0/24 to any port 5013
```

### 3. Configurar HTTPS (Recomendado)

Ver documentación en `CONFIGURAR_HTTPS.md`

### 4. Configurar Backups Automáticos

**Windows - Task Scheduler:**
```powershell
# Script de backup
$env:PGPASSWORD="postgres"
$fecha = Get-Date -Format "yyyyMMdd_HHmmss"
pg_dump -U postgres iso27001_certification > "backups\backup_$fecha.sql"
```

**Ubuntu - Cron:**
```bash
# Agregar a crontab
(crontab -l 2>/dev/null; echo "0 2 * * * pg_dump -U postgres iso27001_certification > /path/to/backups/backup_\$(date +\%Y\%m\%d).sql") | crontab -
```

---

## 📞 Soporte

### Información del Sistema

**Para reportar problemas, incluir:**

1. Sistema operativo y versión
2. Logs relevantes
3. Pasos para reproducir el problema
4. Resultado esperado vs obtenido

### Verificación Rápida del Sistema

```bash
# Crear reporte automático
./generar_reporte_sistema.sh > reporte.txt
```

---

## 📄 Licencia

[Especificar licencia del proyecto]

---

**Última actualización:** Enero 2026  
**Versión del instalador:** 1.0.0  
**Compatible con:** Windows 10/11, Ubuntu 24.04 LTS
