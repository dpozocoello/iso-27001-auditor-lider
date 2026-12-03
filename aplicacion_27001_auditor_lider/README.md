# Sistema ISO 27001 v2.0 - Guía Completa

## Novedades Versión 2.0

### 🎯 Nuevas Características

1. **Módulo de Administración Completo**
   - Dashboard con métricas en tiempo real
   - Gestión avanzada de cuestionarios
   - Importación CSV con validación de unicidad
   - API REST para integraciones

2. **Biblioteca de Documentos**
   - Gestión categorizada de documentos
   - Normas ISO, guías, plantillas
   - Sistema de favoritos
   - Preview de documentos

3. **Portal Educativo ISOs**
   - Información detallada de 10+ ISOs
   - Comparativa inter(normas
   - Guías de implementación
   - Casos de éxito

4. **Validación de Unicidad**
   - Hash MD5 de preguntas
   - Detección automática de duplicados
   - Backup antes de importaciones

5. **Instaladores Profesionales**
   - Windows y Ubuntu mejorados
   - Migración automática desde v1
   - Rollback de seguridad

---

## Instalación

### Desde Cero

**Windows:**
```powershell
cd aplicacion_27001_auditor_lider
.\instaladores\windows\INSTALADOR_WINDOWS_V2.bat
```

**Ubuntu:**
```bash
cd aplicacion_27001_auditor_lider
sudo ./instaladores/ubuntu/instalador_ubuntu_v2.sh
```

### Migración desde v1.0

**Windows:**
```powershell
.\instaladores\windows\ACTUALIZAR_DESDE_V1.bat
```

**Ubuntu:**
```bash
sudo ./instaladores/ubuntu/actualizar_desde_v1.sh
```

---

## Uso del Sistema

### Acceso al Portal

```
URL: http://localhost:5013

Credenciales Admin:
Email: admin@iso27001.com
Password: admin123
```

### Panel de Administración

Acceder a: `http://localhost:5013/admin/dashboard`

**Funcionalidades:**
- Ver estadísticas del sistema
- Gestionar preguntas
- Importar cuestionarios CSV
- Administrar usuarios
- Monitorear evaluaciones activas

### Importar Preguntas desde CSV

1. Ir a **Admin > Cuestionarios > Importar**
2. Seleccionar archivo CSV (formato: banco_3000_preguntas.csv)
3. Opciones:
   - ☑ Validar unicidad
   - ☑ Crear backup automático
   - ☐ Reemplazar banco completo
4. Click en **Importar**

### Biblioteca de Documentos

Acceder a: `http://localhost:5013/biblioteca`

**Categorías:**
- **Normas ISO**: ISO 27001, 27002, 27005, etc.
- **Guías de Estudio**: Material de capacitación
- **Casos Prácticos**: Ejemplos reales
- **Plantillas**: SOA, Risk Assessment, etc.

### Portal ISOs

Acceder a: `http://localhost:5013/isos`

**Contenido:**
- Descripción de cada ISO
- Requisitos y beneficios
- Proceso de certificación
- Relación entre normas
- Recursos adicionales

---

## Estructura del Proyecto

```
aplicacion_27001_auditor_lider/
├── app/
│   ├── admin/           # Módulo administración
│   ├── biblioteca/      # Gestión documentos
│   ├── isos/            # Portal ISOs
│   ├── evaluacion/      # Sistema evaluaciones
│   ├── resultados/      # Resultados y reportes
│   ├── auth/            # Autenticación
│   └── templates/       # Plantillas HTML
├── database/            # Scripts SQL
├── documentos/          # Biblioteca de archivos
│   ├── normas/
│   ├── guias/
│   └── plantillas/
├── instaladores/        # Paquetes instalación
│   ├── windows/
│   └── ubuntu/
└── static/              # Archivos estáticos
```

---

## API REST Administración

### Autenticación

Todos los endpoints requieren:
- Login como administrador
- Sesión activa

### Endpoints Disponibles

**Estadísticas:**
```
GET /admin/api/stats
```

**Gestión de Preguntas:**
```
POST /admin/cuestionarios/upload    # Importar CSV
GET  /admin/cuestionarios           # Listar preguntas
```

**Evaluaciones:**
```
GET /admin/api/evaluaciones/activas  # Listar activas
```

---

## Base de Datos

### Nuevas Tablas v2.0

```sql
preguntas_hash          -- Validación unicidad
importaciones_csv       -- Log de importaciones  
documentos              -- Biblioteca
documentos_favoritos    -- Favoritos por usuario
isos_info               -- Información ISOs
actividad_sistema       -- Auditoría del sistema
```

### Migración

El script `database/05_migracion_v2.sql` se ejecuta automáticamente durante la instalación.

**Migración manual:**
```bash
psql -U postgres -d iso27001_certification -f database/05_migracion_v2.sql
```

---

## Troubleshooting

### Puerto 5013 en uso

**Windows:**
```powershell
netstat -ano | findstr :5013
taskkill /PID [PID] /F
```

**Ubuntu:**
```bash
sudo lsof -i :5013
sudo kill [PID]
```

### Error de importación CSV

**Verificar formato:**
- Encoding: UTF-8
- Todas las columnas requeridas presentes
- Números de pregunta únicos

### Preguntas duplicadas

El sistema detecta automáticamente duplicados mediante:
- Hash MD5 del texto completo
- Hash MD5 solo del texto de pregunta
- Comparación de número de pregunta

---

## Desarrollo

### Ejecutar en modo desarrollo

```bash
cd aplicacion_27001_auditor_lider
python run.py
```

### Ejecutar en producción

```bash
python run_production.py
```

### Tests

```bash
pytest tests/
```

---

## Licencia

[Especificar licencia]

---

## Contacto y Soporte

- Documentación: `README_COMPLETO.md`
- Issues: [URL del repositorio]
- Email: soporte@iso27001system.com

---

**Versión:** 2.0.0  
**Fecha:** Enero 2026  
**Autor:** Sistema ISO 27001 Team
