# Resumen de Configuración de Inicio Automático

## 🚀 Sistema Configurado para Inicio Automático

Se han creado **3 opciones** para que el portal ISO 27001:2022 esté siempre disponible:

---

## ✅ Opción 1: Servicio de Windows con NSSM (RECOMENDADO PARA PRODUCCIÓN)

**Archivo:** [`instalar_servicio.bat`](file:///d:/Users/javier.pozo/Documents/Ducumentos_PostgreSQL/scripts/ISO-27001-auditor-lider/instalar_servicio.bat)

### Cómo Instalar:

1. **Instalar NSSM:**
   ```powershell
   choco install nssm -y
   ```
   O descargar desde: https://nssm.cc/download

2. **Ejecutar como Administrador:**
   - Click derecho en `instalar_servicio.bat`
   - "Ejecutar como administrador"

3. **¡Listo!** El servicio se instalará y el portal estará disponible en http://localhost:5013

### Ventajas:
- ✅ Servicio nativo de Windows
- ✅ Se inicia incluso SIN login de usuario
- ✅ Gestión desde "Servicios" de Windows (`services.msc`)
- ✅ Reinicio automático si falla
- ✅ Logs centralizados en `logs/`

### Gestión:
```powershell
nssm status ISO27001Portal    # Ver estado
nssm stop ISO27001Portal      # Detener
nssm restart ISO27001Portal   # Reiniciar
nssm remove ISO27001Portal confirm  # Desinstalar
```

---

## ✅ Opción 2: Tarea Programada (MÁS SIMPLE, NO REQUIERE NSSM)

**Archivo:** [`configurar_inicio_automatico.bat`](file:///d:/Users/javier.pozo/Documents/Ducumentos_PostgreSQL/scripts/ISO-27001-auditor-lider/configurar_inicio_automatico.bat)

### Cómo Instalar:

1. **Ejecutar como Administrador:**
   - Click derecho en `configurar_inicio_automatico.bat`
   - "Ejecutar como administrador"

2. **¡Listo!** El portal se iniciará automáticamente al arrancar Windows

### Ventajas:
- ✅ No requiere software adicional
- ✅ Fácil de configurar
- ✅ Integrado en Windows

### Limitación:
- ⚠️ Requiere que el usuario esté logueado

### Verificar:
1. Abrir "Programador de tareas" (`Win + R` → `taskschd.msc`)
2. Buscar tarea "ISO27001Portal"

---

## ✅ Opción 3: Servidor de Producción con Waitress

**Archivo:** [`run_production.py`](file:///d:/Users/javier.pozo/Documents/Ducumentos_PostgreSQL/scripts/ISO-27001-auditor-lider/run_production.py)

### Uso:

```powershell
python run_production.py
```

### Características:
- ✅ Servidor WSGI profesional (no desarrollo)
- ✅ Multi-threaded (4 usuarios simultáneos)
- ✅ Estable para producción en Windows
- ✅ Host: 0.0.0.0 (accesible desde red local)
- ✅ Puerto: 5013

---

## 📋 Archivos de Inicio Creados

| Archivo | Descripción |
|---------|-------------|
| `instalar_servicio.bat` | Instala servicio de Windows con NSSM |
| `configurar_inicio_automatico.bat` | Configura Task Scheduler |
| `iniciar_portal.bat` | Script de inicio básico |
| `run_production.py` | Servidor Waitress para producción |
| `GUIA_INICIO_AUTOMATICO.md` | Documentación completa |

---

## 🎯 Recomendación de Uso

### Para Servidor/Producción:
1. ✅ Instalar NSSM: `choco install nssm -y`
2. ✅ Ejecutar: `instalar_servicio.bat` (como admin)
3. ✅ Portal disponible 24/7 en http://localhost:5013

### Para Uso Personal/Testing:
1. ✅ Ejecutar: `configurar_inicio_automatico.bat` (como admin)
2. ✅ Portal se inicia al hacer login

---

## 🔍 Verificación

Después de configurar cualquier opción:

1. **Reiniciar el computador**
2. **Esperar 1-2 minutos**
3. **Abrir navegador:**
   - http://localhost:5013
   - Login: admin@iso27001.com / admin123

---

## 📊 Logs

Todos los logs se guardan en `logs/`:

```
logs/
├── service_output.log   # Salida del servicio
├── service_error.log    # Errores del servicio
├── startup.log          # Log de inicio
└── waitress.log         # Log del servidor
```

---

## ⚙️ Comandos Útiles

### Para Servicio NSSM:
```powershell
nssm status ISO27001Portal       # Ver estado
nssm restart ISO27001Portal      # Reiniciar
services.msc                      # Abrir servicios de Windows
```

### Para Task Scheduler:
```powershell
taskschd.msc                                    # Abrir programador
schtasks /Run /TN "ISO27001Portal"             # Ejecutar ahora
schtasks /Delete /TN "ISO27001Portal" /F       # Eliminar
```

### Verificar Puerto:
```powershell
netstat -ano | findstr :5013     # Ver si el puerto está en uso
```

---

## 🌐 Acceso desde Red Local

Para acceder desde otros dispositivos:

1. **Agregar regla de firewall:**
   ```powershell
   netsh advfirewall firewall add rule name="ISO27001Portal" dir=in action=allow protocol=TCP localport=5013
   ```

2. **Obtener IP del servidor:**
   ```powershell
   ipconfig  # Ver IPv4, ej: 192.168.1.100
   ```

3. **Acceder desde otro dispositivo:**
   ```
   http://192.168.1.100:5013
   ```

---

## 🆘 Solución de Problemas

### El portal no inicia:
```powershell
# Ver logs de error
type logs\service_error.log
type logs\startup_error.log
```

### PostgreSQL no está disponible:
```powershell
Get-Service -Name "*postgres*"  # Verificar servicio
```

### Puerto 5013 ocupado:
```powershell
netstat -ano | findstr :5013    # Ver qué lo usa
# Cambiar puerto en run_production.py
```

---

## ✅ Checklist de Instalación

- [ ] Waitress instalado (`pip install waitress`)
- [ ] PostgreSQL corriendo
- [ ] Elegir método de inicio (NSSM o Task Scheduler)
- [ ] Ejecutar script de configuración como administrador
- [ ] Reiniciar PC para probar
- [ ] Verificar acceso a http://localhost:5013
- [ ] Revisar logs en `logs/`

---

**¡El portal ahora está configurado para estar siempre disponible!** 🎉
