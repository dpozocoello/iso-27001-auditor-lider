# Guía de Configuración: Inicio Automático del Portal ISO 27001:2022

## Objetivo

Configurar el portal web para que:
- ✅ Se inicie automáticamente al arrancar Windows
- ✅ Esté siempre disponible sin intervención manual
- ✅ Se reinicie automáticamente si falla
- ✅ Funcione como un servicio de sistema

---

## Opción 1: Servicio de Windows con NSSM (RECOMENDADO)

### Ventajas
- ✅ Servicio nativo de Windows
- ✅ Gestión desde "Servicios" de Windows
- ✅ Reinicio automático en caso de fallo
- ✅ Logs centralizados
- ✅ Puede ejecutarse sin que ningún usuario esté logueado

### Pasos de Instalación

#### 1. Instalar NSSM

**Opción A - Con Chocolatey (recomendado):**
```powershell
# Abrir PowerShell como Administrador
choco install nssm -y
```

**Opción B - Descarga Manual:**
1. Descargar desde: https://nssm.cc/download
2. Extraer `nssm.exe` a `C:\Windows\System32\`

#### 2. Instalar Dependencias

```powershell
cd d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider
pip install -r requirements_web.txt
pip install waitress
```

#### 3. Ejecutar Script de Instalación

```powershell
# Click derecho en el archivo → "Ejecutar como administrador"
instalar_servicio.bat
```

El script automáticamente:
- ✅ Verifica NSSM
- ✅ Configura el servicio "ISO27001Portal"
- ✅ Establece inicio automático
- ✅ Inicia el servicio
- ✅ Configura logs en `logs/`

#### 4. Verificar Instalación

```powershell
# Ver estado del servicio
nssm status ISO27001Portal

# Verificar en navegador
# http://localhost:5013
```

### Gestión del Servicio

```powershell
# Ver estado
nssm status ISO27001Portal

# Detener
nssm stop ISO27001Portal

# Reiniciar
nssm restart ISO27001Portal

# Ver configuración
nssm edit ISO27001Portal

# Desinstalar
nssm remove ISO27001Portal confirm
```

### Gestión desde GUI de Windows

1. Presionar `Win + R`
2. Escribir: `services.msc`
3. Buscar "ISO27001Portal"
4. Click derecho → Propiedades
   - Tipo de inicio: Automático
   - Iniciar/Detener/Reiniciar

---

## Opción 2: Tarea Programada de Windows (ALTERNATIVA)

### Ventajas
- ✅ No requiere software adicional (NSSM)
- ✅ Fácil de configurar
- ✅ Integrado en Windows

### Desventajas
- ⚠️ Requiere que el usuario esté logueado
- ⚠️ Menos robusto que un servicio

### Pasos de Instalación

#### 1. Ejecutar Script de Configuración

```powershell
# Click derecho → "Ejecutar como administrador"
configurar_inicio_automatico.bat
```

#### 2. Verificar Tarea

1. Abrir "Programador de tareas" (`taskschd.msc`)
2. Buscar tarea "ISO27001Portal"
3. Verificar que:
   - Desencadenador: Al iniciar el sistema
   - Acción: Ejecutar Python con run.py

### Gestión de la Tarea

```powershell
# Ejecutar tarea manualmente
schtasks /Run /TN "ISO27001Portal"

# Deshabilitar
schtasks /Change /TN "ISO27001Portal" /DISABLE

# Habilitar
schtasks /Change /TN "ISO27001Portal" /ENABLE

# Eliminar
schtasks /Delete /TN "ISO27001Portal" /F
```

---

## Opción 3: Carpeta de Inicio (MÁS SIMPLE)

### Solo para Pruebas

1. Crear acceso directo de `iniciar_portal.bat`
2. Copiar acceso directo a:
   ```
   C:\Users\<TU_USUARIO>\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup
   ```
3. El portal se iniciará cuando el usuario haga login

**Limitación:** Requiere login de usuario, no es un servicio real

---

## Servidor de Producción: Waitress

Para todas las opciones, se recomienda usar **Waitress** en lugar del servidor de desarrollo de Flask.

### ¿Por qué Waitress?

- ✅ Diseñado para Windows
- ✅ Multi-threaded (maneja múltiples usuarios)
- ✅ Estable y probado en producción
- ✅ No requiere configuración compleja

### Uso

El script `run_production.py` ya está configurado para usar Waitress:

```python
python run_production.py
```

Esto inicia el servidor en:
- Host: 0.0.0.0 (accesible desde red local)
- Puerto: 5013
- Threads: 4 (4 requests simultáneos)

---

## Configuración de Logs

Todos los métodos crean logs en el directorio `logs/`:

```
logs/
├── service_output.log    # Salida del servicio (NSSM)
├── service_error.log     # Errores del servicio (NSSM)
├── startup.log           # Log de inicio
├── waitress.log          # Log del servidor Waitress
└── startup_error.log     # Errores de inicio
```

### Ver Logs en Tiempo Real

```powershell
# PowerShell
Get-Content logs\waitress.log -Wait -Tail 50

# CMD
tail -f logs\waitress.log
```

---

## Configuración de Red

### Acceso desde Otros Dispositivos

Si quieres que el portal sea accesible desde otros computadores en la red:

1. **Verificar Firewall:**
   ```powershell
   # Agregar regla de firewall
   netsh advfirewall firewall add rule name="ISO27001Portal" dir=in action=allow protocol=TCP localport=5013
   ```

2. **Obtener IP del servidor:**
   ```powershell
   ipconfig
   # Buscar IPv4, ejemplo: 192.168.1.100
   ```

3. **Acceder desde otro dispositivo:**
   ```
   http://192.168.1.100:5013
   ```

### Cambiar Puerto

Si el puerto 5013 está ocupado, editar en:
- `run_production.py`: línea `port = 5013`
- O usar variable de entorno: `set PORT=8080`

---

## Verificación de Instalación

### Checklist Post-Instalación

```powershell
# 1. Verificar que PostgreSQL esté corriendo
Get-Service -Name "*postgres*"

# 2. Verificar servicio/tarea del portal
# Con NSSM:
nssm status ISO27001Portal
# Con Task Scheduler:
schtasks /Query /TN "ISO27001Portal"

# 3. Verificar puerto 5013
netstat -ano | findstr :5013

# 4. Probar acceso
Start-Process "http://localhost:5013"
```

### Prueba de Reinicio

1. Reiniciar el computador
2. Esperar 1-2 minutos
3. Abrir navegador en `http://localhost:5013`
4. Debería cargar automáticamente

---

## Solución de Problemas

### El servicio no inicia

```powershell
# Ver logs de error
type logs\service_error.log
type logs\startup_error.log

# Verificar que Python esté en PATH
python --version

# Verificar que la base de datos esté accesible
psql -U postgres -d iso27001_certification -c "SELECT 1"
```

### Puerto 5013 en uso

```powershell
# Ver qué proceso usa el puerto
netstat -ano | findstr :5013

# Matar proceso (reemplazar <PID> con el número del proceso)
taskkill /PID <PID> /F
```

### Servicio se detiene solo

1. Revisar `logs/service_error.log`
2. Verificar que todas las dependencias estén instaladas:
   ```powershell
   pip install -r requirements_web.txt
   ```
3. Verificar conexión a PostgreSQL

### No se puede acceder desde http://localhost:5013

```powershell
# Verificar que el servicio esté corriendo
nssm status ISO27001Portal

# Verificar que el puerto esté escuchando
netstat -ano | findstr :5013

# Reiniciar servicio
nssm restart ISO27001Portal
```

---

## Mantenimiento

### Actualizar el Portal

```powershell
# 1. Detener servicio
nssm stop ISO27001Portal

# 2. Actualizar código (git pull o copiar archivos)

# 3. Actualizar dependencias
pip install -r requirements_web.txt --upgrade

# 4. Reiniciar servicio
nssm start ISO27001Portal
```

### Backup Automático

Considerar configurar backup de:
- Base de datos PostgreSQL
- Directorio de resultados PDF
- Código del portal

---

## Resumen de Archivos Creados

| Archivo | Propósito |
|---------|-----------|
| `instalar_servicio.bat` | Instala servicio con NSSM |
| `configurar_inicio_automatico.bat` | Configura Task Scheduler |
| `iniciar_portal.bat` | Script de inicio básico |
| `run_production.py` | Servidor Waitress para producción |
| `requirements_web.txt` | Incluye Waitress |

---

## Recomendación Final

**Para uso en producción/servidor:**
- ✅ Usar **Opción 1 (NSSM Servicio)**
- ✅ Servidor: **Waitress** (`run_production.py`)
- ✅ Logs habilitados en `logs/`
- ✅ Firewall configurado si acceso remoto

**Para uso personal/desarrollo:**
- ✅ Usar **Opción 2 (Task Scheduler)**
- ✅ Servidor: Flask development (`run.py`) o Waitress
- ✅ Sin necesidad de NSSM

---

## Próximos Pasos Sugeridos

1. ✅ Instalar como servicio con NSSM
2. ✅ Configurar backup automático de PostgreSQL
3. ✅ Considerar certificado SSL para HTTPS (opcional)
4. ✅ Configurar monitoreo de servicio
5. ✅ Documentar procedimiento de recuperación

---

**El portal ahora estará disponible 24/7 automáticamente!** 🎉
