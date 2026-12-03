# 🎉 SERVIDOR ACTIVO - Portal ISO 27001:2022

## ✅ Estado del Servidor

**El servidor Flask está CORRIENDO correctamente!**

- 🟢 Puerto: **5013**
- 🟢 Estado: **ACTIVO**
- 🟢 Proceso: **RUNNING**
- 🟢 Escuchando en: **0.0.0.0:5013** (todas las interfaces)

---

## 🌐 Cómo Acceder al Portal

### Opción 1: localhost
```
http://localhost:5013
```

### Opción 2: 127.0.0.1
```
http://127.0.0.1:5013
```

---

## 👤 Credenciales de Prueba

**Usuario:** admin@iso27001.com  
**Contraseña:** admin123

---

## 🔍 Pasos para Acceder

1. **Abrir navegador** (Chrome, Firefox, Edge)
2. **Escribir en la barra de direcciones:**
   ```
   http://localhost:5013
   ```
3. **Presionar Enter**
4. **Deberías ver:** La página principal del portal ISO 27001:2022

---

## ⚠️ Si Aún No Se Abre

### Verificar Firewall

Es posible que el firewall esté bloqueando la conexión local. Intenta:

1. **Desactivar temporalmente el firewall de Windows** (para probar)
2. O **agregar excepción:**
   ```powershell
   netsh advfirewall firewall add rule name="ISO27001-5013" dir=in action=allow protocol=TCP localport=5013
   ```

### Limpiar Caché del Navegador

1. Presionar `Ctrl + Shift + Delete`
2. Limpiar caché
3. Intentar nuevamente

### Usar Modo Incógnito

1. Abrir ventana de incógnito/privado
2. Ir a http://localhost:5013

### Probar con Otro Navegador

Si usas Firefox, prueba con:
- Chrome
- Microsoft Edge
- Brave

---

## 🖥️ Mantener el Servidor Corriendo

**IMPORTANTE:** Para que el portal funcione, el servidor debe estar corriendo.

### Actualmente el servidor está en una terminal PowerShell

**NO CIERRES** la ventana de PowerShell donde está corriendo el servidor.

Verás mensajes como:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5013
 * Debugger is active!
```

### Para Uso Permanente

Para que se inicie automáticamente (como configuramos antes):

**Opción A - Servicio Windows (después de probar que funciona):**
```powershell
# Click derecho → Ejecutar como Administrador
instalar_servicio.bat
```

**Opción B - Tarea Programada:**
```powershell
# Click derecho → Ejecutar como Administrador
configurar_inicio_automatico.bat
```

---

## 📊 Verificar que el Servidor Está Activo

Ejecutar en PowerShell:
```powershell
netstat -ano | findstr :5013
```

Deberías ver algo como:
```
TCP    0.0.0.0:5013    0.0.0.0:0    LISTENING    12548
```

---

## 🆘 Troubleshooting Adicional

### Error: "Address already in use"

Significa que el puerto 5013 ya está ocupado:

```powershell
# Ver qué está usando el puerto
netstat -ano | findstr :5013

# Matar el proceso (reemplazar <PID>)
taskkill /PID <PID> /F

# Reiniciar servidor
python run.py
```

### Error: "No module named 'app'"

```powershell
# Asegurarse de estar en el directorio correcto
cd d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider

# Verificar estructura
dir app

# Reinstalar dependencias
pip install -r requirements_web.txt
```

### Error de Base de Datos

```powershell
# Verificar PostgreSQL
Get-Service -Name "*postgres*"

# Si no está corriendo, iniciar
Start-Service postgresql-x64-17
```

---

## ✅ Checklist de Verificación

- [ ] Servidor Flask corriendo (no cerrar ventana PowerShell)
- [ ] Puerto 5013 escuchando (verificar con `netstat`)
- [ ] PostgreSQL corriendo
- [ ] Navegador actualizado
- [ ] URL correcta: http://localhost:5013
- [ ] Sin firewall bloqueando puerto 5013

---

## 🎯 Próximo Paso

**¡AHORA INTENTA ACCEDER AL PORTAL!**

1. **Abrir navegador**
2. **Ir a:** http://localhost:5013
3. **Login con:**
   - Email: admin@iso27001.com
   - Password: admin123

---

**El servidor está corriendo correctamente. ¡El portal debería estar accesible ahora!** 🚀
