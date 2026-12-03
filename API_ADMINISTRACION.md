# API de Administración - Sistema ISO 27001:2022

## Resumen

API completa para gestión administrativa del sistema de certificación.

**Base URL:** `/admin/api`  
**Autenticación:** Usuario administrador (`admin@iso27001.com`) + password

---

## Endpoints Disponibles

### 1. Estadísticas del Banco de Preguntas

**GET** `/admin/api/preguntas/estadisticas`

**Descripción:** Obtiene estadísticas completas del banco de preguntas.

**Autenticación:** Requerida (rol administrativo)

**Respuesta:**
```json
{
  "total_preguntas": 2000,
  "preguntas_activas": 2000,
  "preguntas_inactivas": 0,
  "por_dominio": [
    {"dominio": "Planificación (Cláusula 6)", "count": 500},
    {"dominio": "Evaluación del Desempeño (Cláusula 9)", "count": 375},
    ...
  ],
  "por_nivel": [
    {"nivel": "Intermedio", "count": 800},
    {"nivel": "Avanzado", "count": 600},
    {"nivel": "Básico", "count": 600}
  ]
}
```

**Ejemplos de uso:**

```javascript
// JavaScript
fetch('/admin/api/preguntas/estadisticas', {
  credentials: 'include'
})
.then(r => r.json())
.then(data => console.log(data));
```

```powershell
# PowerShell
Invoke-WebRequest -Uri "http://localhost:5013/admin/api/preguntas/estadisticas" `
  -UseDefaultCredentials
```

---

### 2. Restaurar Preguntas

**POST** `/admin/api/preguntas/restaurar`

**Descripción:** Activa TODAS las preguntas del banco (marca `activa=true`).

**Autenticación:** Requerida + password

**Body (JSON):**
```json
{
  "password": "admin123"
}
```

**Respuesta Exitosa:**
```json
{
  "success": true,
  "mensaje": "2000 preguntas restauradas a estado activo",
  "total_activas": 2000
}
```

**Errores:**
- `401` - No autenticado
- `403` - Password incorrecto o sin privilegios
- `500` - Error de servidor

**Ejemplo:**
```javascript
fetch('/admin/api/preguntas/restaurar', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  credentials: 'include',
  body: JSON.stringify({password: 'admin123'})
})
.then(r => r.json())
.then(data => console.log(data));
```

---

### 3. Reiniciar Timer de Evaluación

**POST** `/admin/api/evaluacion/<id>/timer/reiniciar`

**Descripción:** Reinicia completamente el timer de una evaluación en progreso.

**Parámetros URL:**
- `id` - ID de la evaluación

**Body (JSON):**
```json
{
  "password": "admin123",
  "minutos": 120
}
```

**Campos:**
- `password` (requerido): Password del administrador
- `minutos` (opcional): Minutos a configurar (default: 120)

**Respuesta Exitosa:**
```json
{
  "success": true,
  "mensaje": "Timer reiniciado a 120 minutos",
  "id_evaluacion": 3,
  "tiempo_restante_segundos": 7200,
  "nueva_hora_inicio": "2026-01-20T20:15:00"
}
```

**Ejemplo:**
```javascript
// Reiniciar timer de evaluación #3 a 90 minutos
fetch('/admin/api/evaluacion/3/timer/reiniciar', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  credentials: 'include',
  body: JSON.stringify({
    password: 'admin123',
    minutos: 90
  })
})
.then(r => r.json())
.then(data => console.log(data));
```

---

### 4. Agregar Tiempo a Evaluación

**POST** `/admin/api/evaluacion/<id>/timer/agregar`

**Descripción:** Agrega tiempo adicional SIN reiniciar el timer.

**Parámetros URL:**
- `id` - ID de la evaluación

**Body (JSON):**
```json
{
  "password": "admin123",
  "minutos": 30
}
```

**Respuesta Exitosa:**
```json
{
  "success": true,
  "mensaje": "30 minutos agregados",
  "id_evaluacion": 3,
  "tiempo_restante_segundos": 5400
}
```

**UsoCaso:** Usuario necesita 30 minutos adicionales sin perder progreso del timer.

**Ejemplo:**
```javascript
// Agregar 15 minutos a evaluación en curso
fetch('/admin/api/evaluacion/3/timer/agregar', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  credentials: 'include',
  body: JSON.stringify({
    password: 'admin123',
    minutos: 15
  })
})
.then(r => r.json())
.then(data => console.log(data));
```

---

### 5. Listar Evaluaciones Activas

**GET** `/admin/api/evaluaciones/activas`

**Descripción:** Lista todas las evaluaciones en progreso con información del timer.

**Autenticación:** Requerida (rol admin)

**Respuesta:**
```json
{
  "total": 2,
  "evaluaciones": [
    {
      "id_evaluacion": 3,
      "id_usuario": 1,
      "usuario": "Diego Javier Pozo Coello",
      "email": "admin@iso27001.com",
      "fecha_inicio": "2026-01-20T19:00:00",
      "tiempo_restante_segundos": 3600,
      "esta_activa": true
    },
    ...
  ]
}
```

**Uso:** Monitorear qué evaluaciones están en curso.

---

### 6. Limpiar Banco de Preguntas (⚠️ PELIGROSO)

**POST** `/admin/api/preguntas/limpiar`

**Descripción:** Elimina TODAS las preguntas del banco.

**⚠️ ADVERTENCIA:** Esta operación es IRREVERSIBLE. Use con extrema precaución.

**Body (JSON):**
```json
{
  "password": "admin123",
  "confirmacion": "ELIMINAR TODO"
}
```

**Campos:**
- `password` (requerido): Password del administrador
- `confirmacion` (requerido): Debe ser exactamente `"ELIMINAR TODO"`

**Respuesta Exitosa:**
```json
{
  "success": true,
  "mensaje": "Banco de preguntas limpiado",
  "preguntas_eliminadas": 2000,
  "detalles_eliminados": 150
}
```

**Uso:** Solo para limpiar completamente antes de cargar nuevo banco de preguntas.

**Ejemplo:**
```javascript
// ⚠️ PELIGROSO - Solo usar cuando sea absolutamente necesario
fetch('/admin/api/preguntas/limpiar', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  credentials: 'include',
  body: JSON.stringify({
    password: 'admin123',
    confirmacion: "ELIMINAR TODO"
  })
})
.then(r => r.json())
.then(data => console.log(data));
```

---

## Flujos de Trabajo Comunes

### Escenario 1: Usuario necesita más tiempo en evaluación

```javascript
// 1. Listar evaluaciones activas  
const resp1 = await fetch('/admin/api/evaluaciones/activas');
const {evaluaciones} = await resp1.json();

// 2. Agregar 30 minutos a evaluación específica
const resp2 = await fetch(`/admin/api/evaluacion/${evaluaciones[0].id_evaluacion}/timer/agregar`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({password: 'admin123', minutos: 30})
});

const result = await resp2.json();
console.log(result.mensaje); // "30 minutos agregados"
```

### Escenario 2: Reiniciar completamente un examen

```javascript
// Reiniciar evaluación #5 a 120 minutos desde cero
await fetch('/admin/api/evaluacion/5/timer/reiniciar', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({password: 'admin123', minutos: 120})
});
```

### Escenario 3: Verificar estado del banco de preguntas

```javascript
// Obtener estadísticas
const stats = await fetch('/admin/api/preguntas/estadisticas').then(r => r.json());
console.log(`Banco: ${stats.total_preguntas} preguntas`);
console.log(`Activas: ${stats.preguntas_activas}`);
```

---

## Códigos de Respuesta HTTP

| Código | Significado |
|--------|-------------|
| `200` | Operación exitosa |
| `400` | Solicitud incorrecta (datos faltantes/inválidos) |
| `401` | No autenticado (requiere login) |
| `403` | Sin privilegios (password incorrecto o usuario no admin) |
| `404` | Recurso no encontrado (evaluación inexistente) |
| `500` | Error interno del servidor |

---

## Autenticación

Todos los endpoints requieren:

1. **Sesión activa** (login previo)
2. **Usuario administrador** (`admin@iso27001.com`)
3. **Password del admin** en endpoints que modifican datos

### Credenciales por Defecto

```
Email: admin@iso27001.com
Password: admin123
```

**⚠️ IMPORTANTE:** Cambiar password por defecto en producción.

---

## Seguridad

### Mejores Prácticas

1. **Cambiar password admin** inmediatamente después del despliegue
2. **HTTPS obligatorio** en producción
3. **Rate limiting** en endpoints de administración
4. **Auditoría** de todas las acciones administrativas
5. **Backup** antes de operaciones de limpieza

### Logs

Todas las operaciones administrativas se registran en:
```
logs/admin_actions.log
```

---

## Scripts de Utilidad

### PowerShell: Monitoreo de Evaluaciones

```powershell
# Script para monitorear evaluaciones activas
function Get-EvaluacionesActivas {
    $resp = Invoke-WebRequest -Uri "http://localhost:5013/admin/api/evaluaciones/activas" `
        -UseDefaultCredentials `
        -Method GET
    
    $data = $resp.Content | ConvertFrom-Json
    
    Write-Host "Evaluaciones activas: $($data.total)"
    foreach ($eval in $data.evaluaciones) {
        $mins = [math]::Floor($eval.tiempo_restante_segundos / 60)
        Write-Host "  ID $($eval.id_evaluacion): $($eval.usuario) - $mins minutos restantes"
    }
}

# Ejecutar cada 5 minutos
while ($true) {
    Get-EvaluacionesActivas
    Start-Sleep -Seconds 300
}
```

### Python: Agregar Tiempo Mass

```python
import requests
import json

def agregar_tiempo_todas(password, minutos):
    """Agregar tiempo a TODAS las evaluaciones activas"""
    
    # Obtener evaluaciones activas
    resp = requests.get('http://localhost:5013/admin/api/evaluaciones/activas')
    evaluaciones = resp.json()['evaluaciones']
    
    # Agregar tiempo a cada una
    for ev in evaluaciones:
        resp = requests.post(
            f'http://localhost:5013/admin/api/evaluacion/{ev["id_evaluacion"]}/timer/agregar',
            json={'password': password, 'minutos': minutos}
        )
        print(f"Evaluación {ev['id_evaluacion']}: {resp.json()['mensaje']}")

# Uso: agregar 15 minutos a todas
agregar_tiempo_todas('admin123', 15)
```

---

## Troubleshooting

### Error: "No autorizado"
**Solución:** Verificar que está logueado como admin@iso27001.com

### Error: "Password incorrecto"
**Solución:** Verificar credenciales en el body JSON

### Error: "Evaluación no tiene sesión activa"
**Solución:** La evaluación ya fue finalizada o no se inició correctamente

### Error: "Sesión no activa"
**Solución:** La evaluación ya está finalizada, no se puede modificar timer

---

## Changelog

**v1.0.0** (2026-01-20)
- Implementación inicial
- Endpoints de gestión de preguntas
- Endpoints de gestión de timer
- Sistema de autenticación admin

---

**Documentado:** Enero 2026  
**Versión API:** 1.0  
**Sistema:** ISO 27001:2022 Certification Platform
