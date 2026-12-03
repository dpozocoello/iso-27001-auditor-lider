# Sistema de Certificación ISO 27001:2022 - Auditor Líder

## Descripción General

Sistema completo de certificación ISO 27001:2022 para preparación de exámenes de Auditor Líder, que incluye:
- **Guía de estudio** exhaustiva cubriendo todos los dominios de ISO 27001:2022
- **Banco de 100 preguntas** de nivel certificación con retroalimentación técnica detallada
- **10 casos de estudio** basados en escenarios reales
- **Base de datos PostgreSQL** para gestionar evaluaciones
- **Generador automático de reportes PDF** con respuestas codificadas por colores

---

## Contenido del Proyecto

### Documentos Académicos

1. **Guia_Estudio_ISO27001_2022.md**
   - Guía de estudio completa por dominios
   - Cubre todas las cláusulas 4-10 y Anexo A (93 controles)
   - Incluye principios de auditoría ISO 19011

2. **Banco_Preguntas_ISO27001.md**
   - 100 preguntas de opción múltiple nivel certificación
   - Retroalimentación técnica para cada opción
   - Referencias normativas específicas
   - Distribuidas en 8 dominios

3. **Casos_Estudio_ISO27001.md**
   - 10 casos de estudio con escenarios reales
   - Análisis detallados y soluciones paso a paso
   - Lecciones aprendidas

### Base de Datos PostgreSQL

**Ubicación:** `database/`

1. **01_create_database.sql**
   - Crea la base de datos `iso27001_certification`
   
2. **02_create_schema.sql**
   - 4 tablas principales: `usuarios`, `banco_preguntas`, `evaluaciones`, `detalle_evaluacion`
   - 2 vistas: resumen de evaluaciones y estadísticas de preguntas
   - Índices para optimización de consultas
   - Función inicial de cálculo de resultados

3. **03_insert_preguntas.sql**
   - INSERT de las 100 preguntas con todas sus opciones
   - Retroalimentación técnica completa
   - Referencias normativas

4. **04_funciones_evaluacion.sql**
   - 7 funciones PL/pgSQL:
     - `obtener_preguntas_evaluacion()`: Obtiene las 100 preguntas
     - `registrar_respuesta()`: Registra respuesta y valida corrección
     - `iniciar_evaluacion()`: Crea nueva evaluación
     - `obtener_retroalimentacion_pregunta()`: Obtiene feedback completo
     - `obtener_detalle_evaluacion_completo()`: Datos para reporte PDF
     - `estadisticas_por_dominio()`: Estadísticas por área ISO 27001
     - `finalizar_evaluacion()`: Calcula resultados y actualiza estado

5. **05_datos_ejemplo.sql**
   - 3 usuarios de ejemplo
   - 2 evaluaciones de muestra (1 aprobada, 1 reprobada)
   - Consultas de verificación

### Generador de Reportes PDF

**Archivo:** `generador_reportes_pdf.py`

Características:
- Conexión a PostgreSQL mediante psycopg2
- Generación de PDFs profesionales con fpdf2
- **Encabezado:** Logo ISO 27001, información del usuario, fecha, duración
- **Resumen:** Puntaje total, porcentaje, estado (APROBADO/REPROBADO)
- **Estadísticas por dominio:** Tabla con rendimiento en cada sección
- **Detalle de preguntas:** Las 100 preguntas con:
  - Pregunta y 4 opciones
  - Respuesta del usuario vs respuesta correcta
  - Codificación por colores: ✓ verde (correctas), ✗ rojo (incorrectas)
  - Retroalimentación técnica detallada
  - Referencia normativa
- **Naming automático:** `Resultado_ISO27001_[NombreUsuario]_[YYYYMMDD].pdf`
- **Almacenamiento:** Guardado automático en carpeta `resultados/`

---

## Requisitos del Sistema

### Software Necesario

1. **PostgreSQL 10.15 o superior**
   - Puerto: 5432
   - Usuario: postgres
   - Contraseña: postgres

2. **Python 3.8 o superior**

3. **Dependencias Python:**
   ```
   psycopg2-binary >= 2.9.0
   fpdf2 >= 2.7.0
   ```

---

## Instalación

### Paso 1: Configurar Base de Datos

1. **Verificar que PostgreSQL esté ejecutándose:**
   ```powershell
   psql --version
   ```

2. **Ejecutar scripts SQL en orden:**

   ```powershell
   # Conectarse a PostgreSQL
   psql -U postgres -h localhost -p 5432

   # Ejecutar cada script en orden:
   \i d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider\database\01_create_database.sql

   # Luego conectarse a la nueva base de datos
   \c iso27001_certification

   \i d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider\database\02_create_schema.sql
   \i d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider\database\03_insert_preguntas.sql
   \i d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider\database\04_funciones_evaluacion.sql
   \i d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider\database\05_datos_ejemplo.sql
   ```

3. **Verificar instalación:**
   ```sql
   SELECT COUNT(*) FROM banco_preguntas;  -- Debe retornar 100
   SELECT * FROM v_resumen_evaluaciones;  -- Ver evaluaciones de ejemplo
   ```

### Paso 2: Instalar Dependencias Python

```powershell
cd d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider
pip install -r requirements.txt
```

### Paso 3: Verificar Carpeta de Resultados

La carpeta `resultados` ya debe estar creada. Si no existe:
```powershell
mkdir resultados
```

---

## Uso del Sistema

### 1. Realizar una Evaluación (Manualmente en Base de Datos)

```sql
-- 1. Crear un usuario
INSERT INTO usuarios (nombre_completo, email, organizacion)
VALUES ('Tu Nombre', 'tu.email@ejemplo.com', 'Tu Organización');

-- 2. Iniciar evaluación
SELECT iniciar_evaluacion(1);  -- Retorna ID de evaluación, ej: 3

-- 3. Obtener preguntas
SELECT * FROM obtener_preguntas_evaluacion();

-- 4. Registrar respuestas
SELECT registrar_respuesta(3, 1, 'B', 30);  -- (id_evaluacion, id_pregunta, respuesta, segundos)
SELECT registrar_respuesta(3, 2, 'C', 45);
-- ... continuar con las 100 preguntas

-- 5. Finalizar y calcular resultado
SELECT * FROM finalizar_evaluacion(3);
```

### 2. Generar Reporte PDF

**Opción A - Por ID de Evaluación:**
```powershell
python generador_reportes_pdf.py --evaluacion_id 3
```

**Opción B - Por Email (usa la evaluación más reciente):**
```powershell
python generador_reportes_pdf.py --usuario_email tu.email@ejemplo.com
```

El PDF se generará automáticamente en:
```
d:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider\resultados\Resultado_ISO27001_Tu_Nombre_20260120.pdf
```

### 3. Consultas Útiles

```sql
-- Ver todas las evaluaciones
SELECT * FROM v_resumen_evaluaciones;

-- Estadísticas de una evaluación por dominio
SELECT * FROM estadisticas_por_dominio(1);

-- Ver detalle completo de evaluación
SELECT * FROM obtener_detalle_evaluacion_completo(1);

-- Estadísticas de preguntas (cuáles son más difíciles)
SELECT * FROM v_estadisticas_preguntas
ORDER BY porcentaje_acierto ASC
LIMIT 10;
```

---

## Estructura de la Base de Datos

### Tablas Principales

#### usuarios
- `id_usuario` (PK)
- `nombre_completo`
- `email` (único)
- `organizacion`
- `fecha_registro`
- `activo`

#### banco_preguntas
- `id_pregunta` (PK)
- `dominio` (ej: "Contexto y Liderazgo", "Planificación", etc.)
- `numero_pregunta` (1-100, único)
- `pregunta`
- `opcion_a`, `opcion_b`, `opcion_c`, `opcion_d`
- `respuesta_correcta` (A/B/C/D)
- `retroalimentacion`
- `retroalimentacion_a`, `_b`, `_c`, `_d` (feedback específico por opción)
- `referencia_norma` (ej: "ISO 27001:2022, Cláusula 4.1")
- `nivel_dificultad`
- `activa`

#### evaluaciones
- `id_evaluacion` (PK)
- `id_usuario` (FK)
- `fecha_evaluacion`
- `fecha_finalizacion`
- `puntaje_total` (sobre 100)
- `preguntas_correctas`
- `preguntas_incorrectas`
- `preguntas_totales` (siempre 100)
- `porcentaje`
- `estado` (Aprobada/Reprobada)
- `aprobado` (boolean, TRUE si >= 70%)
- `duracion_minutos`

#### detalle_evaluacion
- `id_detalle` (PK)
- `id_evaluacion` (FK)
- `id_pregunta` (FK)
- `respuesta_usuario` (A/B/C/D)
- `es_correcta` (boolean)
- `tiempo_respuesta_segundos`
- `fecha_respuesta`

### Vistas

- `v_resumen_evaluaciones`: Join de evaluaciones con usuarios
- `v_estadisticas_preguntas`: Estadísticas globales por pregunta

---

## Criterios de Aprobación

- **Puntaje mínimo:** 70% (70 preguntas correctas de 100)
- **Evaluación:** Las 100 preguntas son obligatorias
- **Resultado:** 
  - >= 70%: **APROBADO ✓**
  - < 70%: **REPROBADO ✗**

---

## Dominios Cubiertos

1. **Contexto y Liderazgo** (10 preguntas)
   - Cláusulas 4.1-4.4, 5.1-5.3

2. **Planificación y Evaluación de Riesgos** (15 preguntas)
   - Cláusulas 6.1-6.3

3. **Apoyo y Recursos** (10 preguntas)
   - Cláusulas 7.1-7.5

4. **Operación e Implementación** (15 preguntas)
   - Cláusulas 8.1-8.3

5. **Evaluación del Desempeño** (10 preguntas)
   - Cláusulas 9.1-9.3

6. **Mejora Continua** (10 preguntas)
   - Cláusulas 10.1-10.2

7. **Controles Anexo A** (20 preguntas)
   - 93 controles en 4 temas (Organizacionales, Personas, Físicos, Tecnológicos)

8. **ISO 19011 - Principios de Auditoría** (10 preguntas)
   - Principios de auditoría, competencias, proceso de auditoría

---

## Resolución de Problemas

### Error de Conexión a PostgreSQL

```
Error: could not connect to server
```

**Solución:**
1. Verificar que PostgreSQL esté ejecutándose
2. Verificar credenciales en `generador_reportes_pdf.py` líneas 30-35
3. Verificar puerto 5432 no esté bloqueado por firewall

### Error al Importar psycopg2

```
ModuleNotFoundError: No module named 'psycopg2'
```

**Solución:**
```powershell
pip install psycopg2-binary
```

### Error al Generar PDF

```
UnicodeEncodeError
```

**Solución:** El script usa Arial con soporte UTF-8. Verificar que no haya caracteres especiales problemáticos.

### La Carpeta resultados no se Crea

El script crea la carpeta automáticamente. Si hay error de permisos:
```powershell
mkdir resultados
icacls resultados /grant Users:F
```

---

## Mantenimiento

### Agregar Nuevas Preguntas

```sql
INSERT INTO banco_preguntas (
    numero_pregunta, dominio, pregunta,
    opcion_a, opcion_b, opcion_c, opcion_d,
    respuesta_correcta,
    retroalimentacion_a, retroalimentacion_b, retroalimentacion_c, retroalimentacion_d,
    referencia_norma, nivel_dificultad
) VALUES (
    101, 'Nuevo Dominio', '¿Pregunta nueva?',
    'Opción A', 'Opción B', 'Opción C', 'Opción D',
    'B',
    'Feedback A', 'Feedback B (correcta)', 'Feedback C', 'Feedback D',
    'ISO 27001:2022, Cláusula X.X', 'Medio'
);
```

###Desactivar Preguntas Obsoletas

```sql
UPDATE banco_preguntas
SET activa = FALSE
WHERE id_pregunta = 50;
```

### Limpiar Evaluaciones Antiguas

```sql
-- Eliminar evaluaciones de hace más de 1 año
DELETE FROM evaluaciones
WHERE fecha_evaluacion < CURRENT_DATE - INTERVAL '1 year';
```

---

## Próximas Mejoras Sugeridas

1. **Interfaz Web:** Desarrollar aplicación web para realizar evaluaciones sin SQL manual
2. **Aleatorización:** Orden aleatorio de preguntas y opciones
3. **Tiempo Límite:** Implementar temporizador (ej: 120 minutos)
4. **Gráficos en PDF:** Agregar gráficos de rendimiento por dominio
5. **Multi-idioma:** Soporte para inglés y otros idiomas
6. **Portal de Autoevaluación:** Permitir que usuarios se registren y evalúen online

---

## Licencia y Uso

Este sistema está diseñado con fines educativos para preparación de certificación ISO 27001:2022 Auditor Líder.

**Advertencia:** Las preguntas son de ejemplo educativo. Para certificación oficial, contacte con organismos certificadores acreditados (PECB, BSI, TÜV, etc.).

---

## Soporte

Para preguntas o problemas técnicos:
1. Revisar la sección de Resolución de Problemas
2. Verificar que todos los scripts SQL se ejecutaron correctamente
3. Verificar dependencias Python están instaladas

---

## Créditos

- **Norma Base:** ISO/IEC 27001:2022 - Information Security Management Systems
- **Auditoría:** ISO 19011:2018 - Guidelines for auditing management systems
- **Desarrollo:** Sistema de Certificación ISO 27001:2022 - Enero 2026

---

**¡Éxito en tu preparación para la certificación ISO 27001:2022 Lead Auditor!**
