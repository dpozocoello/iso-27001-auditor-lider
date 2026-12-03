-- ===========================================================
-- Script: 02_create_schema.sql
-- Purpose: Create tables for ISO 27001 Certification System
-- Version: 1.0
-- Date: 2026-01-20
-- ===========================================================
-- Nota: Este script debe ejecutarse conectado a la base de datos 'iso27001_certification'
-- ===========================================================
-- Tabla: usuarios
-- Descripción: Almacena información de los usuarios que realizan evaluaciones
-- ===========================================================
CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario SERIAL PRIMARY KEY,
    nombre_completo VARCHAR(200) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    organizacion VARCHAR(200),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,
    CONSTRAINT chk_email_format CHECK (
        email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    )
);
COMMENT ON TABLE usuarios IS 'Usuarios registrados en el sistema de certificación';
COMMENT ON COLUMN usuarios.id_usuario IS 'Identificador único del usuario';
COMMENT ON COLUMN usuarios.nombre_completo IS 'Nombre completo del usuario evaluado';
COMMENT ON COLUMN usuarios.email IS 'Correo electrónico único del usuario';
COMMENT ON COLUMN usuarios.organizacion IS 'Organización a la que pertenece el usuario';
COMMENT ON COLUMN usuarios.fecha_registro IS 'Fecha y hora de registro en el sistema';
COMMENT ON COLUMN usuarios.activo IS 'Indica si el usuario está activo en el sistema';
-- ===========================================================
-- Tabla: banco_preguntas
-- Descripción: Almacena las 100 preguntas de certificación con sus opciones y respuestas
-- ===========================================================
CREATE TABLE IF NOT EXISTS banco_preguntas (
    id_pregunta SERIAL PRIMARY KEY,
    dominio VARCHAR(100) NOT NULL,
    numero_pregunta INTEGER NOT NULL UNIQUE,
    pregunta TEXT NOT NULL,
    opcion_a TEXT NOT NULL,
    opcion_b TEXT NOT NULL,
    opcion_c TEXT NOT NULL,
    opcion_d TEXT NOT NULL,
    respuesta_correcta CHAR(1) NOT NULL,
    retroalimentacion TEXT NOT NULL,
    retroalimentacion_a TEXT,
    retroalimentacion_b TEXT,
    retroalimentacion_c TEXT,
    retroalimentacion_d TEXT,
    referencia_norma VARCHAR(50),
    nivel_dificultad VARCHAR(20) DEFAULT 'Medio',
    activa BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_respuesta_correcta CHECK (respuesta_correcta IN ('A', 'B', 'C', 'D')),
    CONSTRAINT chk_nivel_dificultad CHECK (
        nivel_dificultad IN ('Fácil', 'Medio', 'Difícil', 'Muy Difícil')
    ),
    CONSTRAINT chk_numero_pregunta CHECK (
        numero_pregunta BETWEEN 1 AND 100
    )
);
COMMENT ON TABLE banco_preguntas IS 'Banco de 100 preguntas para certificación ISO 27001:2022';
COMMENT ON COLUMN banco_preguntas.id_pregunta IS 'Identificador único de la pregunta';
COMMENT ON COLUMN banco_preguntas.dominio IS 'Dominio de ISO 27001 (ej: Contexto y Liderazgo, Planificación, etc.)';
COMMENT ON COLUMN banco_preguntas.numero_pregunta IS 'Número de pregunta (1-100)';
COMMENT ON COLUMN banco_preguntas.pregunta IS 'Texto completo de la pregunta';
COMMENT ON COLUMN bancopreguntas.respuesta_correcta IS 'Letra de la opción correcta (A, B, C, o D)';
COMMENT ON COLUMN banco_preguntas.retroalimentacion IS 'Retroalimentación técnica general sobre la pregunta';
COMMENT ON COLUMN banco_preguntas.retroalimentacion_a IS 'Explicación específica de por qué la opción A es correcta o incorrecta';
COMMENT ON COLUMN banco_preguntas.retroalimentacion_b IS 'Explicación específica de por qué la opción B es correcta o incorrecta';
COMMENT ON COLUMN banco_preguntas.retroalimentacion_c IS 'Explicación específica de por qué la opción C es correcta o incorrecta';
COMMENT ON COLUMN banco_preguntas.retroalimentacion_d IS 'Explicación específica de por qué la opción D es correcta o incorrecta';
COMMENT ON COLUMN banco_preguntas.referencia_norma IS 'Referencia a cláusula de ISO 27001:2022 o control Anexo A';
COMMENT ON COLUMN banco_preguntas.nivel_dificultad IS 'Nivel de dificultad de la pregunta';
-- ===========================================================
-- Tabla: evaluaciones
-- Descripción: Cabecera de cada evaluación realizada por un usuario
-- ===========================================================
CREATE TABLE IF NOT EXISTS evaluaciones (
    id_evaluacion SERIAL PRIMARY KEY,
    id_usuario INTEGER NOT NULL REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
    fecha_evaluacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_finalizacion TIMESTAMP,
    puntaje_total DECIMAL(5, 2),
    preguntas_correctas INTEGER,
    preguntas_incorrectas INTEGER,
    preguntas_totales INTEGER DEFAULT 100,
    porcentaje DECIMAL(5, 2),
    estado VARCHAR(20),
    duracion_minutos INTEGER,
    aprobado BOOLEAN,
    observaciones TEXT,
    CONSTRAINT chk_estado CHECK (
        estado IN (
            'En Progreso',
            'Finalizada',
            'Cancelada',
            'Aprobada',
            'Reprobada'
        )
    ),
    CONSTRAINT chk_puntaje CHECK (
        puntaje_total >= 0
        AND puntaje_total <= 100
    ),
    CONSTRAINT chk_porcentaje CHECK (
        porcentaje >= 0
        AND porcentaje <= 100
    ),
    CONSTRAINT chk_preguntas_correctas CHECK (
        preguntas_correctas >= 0
        AND preguntas_correctas <= 100
    ),
    CONSTRAINT chk_duracion CHECK (duracion_minutos >= 0)
);
COMMENT ON TABLE evaluaciones IS 'Registro de evaluaciones realizadas por usuarios';
COMMENT ON COLUMN evaluaciones.id_evaluacion IS 'Identificador único de la evaluación';
COMMENT ON COLUMN evaluaciones.id_usuario IS 'Usuario que realizó la evaluación';
COMMENT ON COLUMN evaluaciones.fecha_evaluacion IS 'Fecha y hora de inicio de la evaluación';
COMMENT ON COLUMN evaluaciones.fecha_finalizacion IS 'Fecha y hora de finalización de la evaluación';
COMMENT ON COLUMN evaluaciones.puntaje_total IS 'Puntaje total obtenido (sobre 100)';
COMMENT ON COLUMN evaluaciones.preguntas_correctas IS 'Cantidad de preguntas respondidas correctamente';
COMMENT ON COLUMN evaluaciones.porcentaje IS 'Porcentaje de acierto';
COMMENT ON COLUMN evaluaciones.estado IS 'Estado de la evaluación (Aprobada >= 70%, Reprobada < 70%)';
COMMENT ON COLUMN evaluaciones.aprobado IS 'Indica si la evaluación fue aprobada (>= 70%)';
-- ===========================================================
-- Tabla: detalle_evaluacion
-- Descripción: Detalle de cada respuesta dada por el usuario en una evaluación
-- ===========================================================
CREATE TABLE IF NOT EXISTS detalle_evaluacion (
    id_detalle SERIAL PRIMARY KEY,
    id_evaluacion INTEGER NOT NULL REFERENCES evaluaciones(id_evaluacion) ON DELETE CASCADE,
    id_pregunta INTEGER NOT NULL REFERENCES banco_preguntas(id_pregunta),
    respuesta_usuario CHAR(1),
    es_correcta BOOLEAN,
    tiempo_respuesta_segundos INTEGER,
    fecha_respuesta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_respuesta_usuario CHECK (
        respuesta_usuario IN ('A', 'B', 'C', 'D')
        OR respuesta_usuario IS NULL
    ),
    CONSTRAINT chk_tiempo_respuesta CHECK (tiempo_respuesta_segundos >= 0),
    CONSTRAINT uq_evaluacion_pregunta UNIQUE (id_evaluacion, id_pregunta)
);
COMMENT ON TABLE detalle_evaluacion IS 'Detalle de respuestas de cada evaluación';
COMMENT ON COLUMN detalle_evaluacion.id_detalle IS 'Identificador único del detalle';
COMMENT ON COLUMN detalle_evaluacion.id_evaluacion IS 'Evaluación a la que pertenece esta respuesta';
COMMENT ON COLUMN detalle_evaluacion.id_pregunta IS 'Pregunta respondida';
COMMENT ON COLUMN detalle_evaluacion.respuesta_usuario IS 'Opción seleccionada por el usuario (A, B, C, D o NULL si no respondió)';
COMMENT ON COLUMN detalle_evaluacion.es_correcta IS 'Indica si la respuesta fue correcta';
COMMENT ON COLUMN detalle_evaluacion.tiempo_respuesta_segundos IS 'Tiempo que tomó responder la pregunta en segundos';
-- ===========================================================
-- Índices para mejorar el rendimiento de consultas
-- ===========================================================
-- Índices en tabla usuarios
CREATE INDEX idx_usuarios_email ON usuarios(email);
CREATE INDEX idx_usuarios_fecha_registro ON usuarios(fecha_registro DESC);
-- Índices en tabla banco_preguntas
CREATE INDEX idx_preguntas_dominio ON banco_preguntas(dominio);
CREATE INDEX idx_preguntas_nivel ON banco_preguntas(nivel_dificultad);
CREATE INDEX idx_preguntas_activa ON banco_preguntas(activa);
-- Índices en tabla evaluaciones
CREATE INDEX idx_evaluaciones_usuario ON evaluaciones(id_usuario);
CREATE INDEX idx_evaluaciones_fecha ON evaluaciones(fecha_evaluacion DESC);
CREATE INDEX idx_evaluaciones_estado ON evaluaciones(estado);
CREATE INDEX idx_evaluaciones_aprobado ON evaluaciones(aprobado);
-- Índices en tabla detalle_evaluacion
CREATE INDEX idx_detalle_evaluacion ON detalle_evaluacion(id_evaluacion);
CREATE INDEX idx_detalle_pregunta ON detalle_evaluacion(id_pregunta);
CREATE INDEX idx_detalle_correcta ON detalle_evaluacion(es_correcta);
-- ===========================================================
-- Vista: resumen_evaluaciones
-- Descripción: Vista que combina información de evaluaciones con datos del usuario
-- ===========================================================
CREATE OR REPLACE VIEW v_resumen_evaluaciones AS
SELECT e.id_evaluacion,
    u.id_usuario,
    u.nombre_completo,
    u.email,
    u.organizacion,
    e.fecha_evaluacion,
    e.fecha_finalizacion,
    e.preguntas_correctas,
    e.preguntas_incorrectas,
    e.preguntas_totales,
    e.porcentaje,
    e.estado,
    e.aprobado,
    e.duracion_minutos,
    CASE
        WHEN e.aprobado = TRUE THEN 'APROBADO'
        WHEN e.aprobado = FALSE THEN 'REPROBADO'
        ELSE 'PENDIENTE'
    END AS resultado_texto
FROM evaluaciones e
    INNER JOIN usuarios u ON e.id_usuario = u.id_usuario
ORDER BY e.fecha_evaluacion DESC;
COMMENT ON VIEW v_resumen_evaluaciones IS 'Vista con resumen completo de evaluaciones y datos de usuario';
-- ===========================================================
-- Vista: estadisticas_preguntas
-- Descripción: Estadísticas de cada pregunta (cuántas veces se ha respondido correctamente)
-- ===========================================================
CREATE OR REPLACE VIEW v_estadisticas_preguntas AS
SELECT bp.id_pregunta,
    bp.numero_pregunta,
    bp.dominio,
    bp.nivel_dificultad,
    COUNT(de.id_detalle) AS total_respuestas,
    SUM(
        CASE
            WHEN de.es_correcta = TRUE THEN 1
            ELSE 0
        END
    ) AS respuestas_correctas,
    SUM(
        CASE
            WHEN de.es_correcta = FALSE THEN 1
            ELSE 0
        END
    ) AS respuestas_incorrectas,
    CASE
        WHEN COUNT(de.id_detalle) > 0 THEN ROUND(
            (
                CAST(
                    SUM(
                        CASE
                            WHEN de.es_correcta = TRUE THEN 1
                            ELSE 0
                        END
                    ) AS NUMERIC
                ) / COUNT(de.id_detalle) * 100
            ),
            2
        )
        ELSE 0
    END AS porcentaje_acierto
FROM banco_preguntas bp
    LEFT JOIN detalle_evaluacion de ON bp.id_pregunta = de.id_pregunta
WHERE bp.activa = TRUE
GROUP BY bp.id_pregunta,
    bp.numero_pregunta,
    bp.dominio,
    bp.nivel_dificultad
ORDER BY bp.numero_pregunta;
COMMENT ON VIEW v_estadisticas_preguntas IS 'Estadísticas de rendimiento por pregunta';
-- ===========================================================
-- Función: calcular_resultado_evaluacion
-- Descripción: Calcula el puntaje final de una evaluación y determina si aprobó
-- ===========================================================
CREATE OR REPLACE FUNCTION calcular_resultado_evaluacion(p_id_evaluacion INTEGER) RETURNS TABLE (
        total_preguntas INTEGER,
        correctas INTEGER,
        incorrectas INTEGER,
        porcentaje NUMERIC,
        aprobado BOOLEAN,
        estado VARCHAR
    ) AS $$
DECLARE v_correctas INTEGER;
v_incorrectas INTEGER;
v_total INTEGER;
v_porcentaje NUMERIC;
v_aprobado BOOLEAN;
v_estado VARCHAR(20);
BEGIN -- Contar respuestas correctas e incorrectas
SELECT COUNT(*) FILTER (
        WHERE es_correcta = TRUE
    ),
    COUNT(*) FILTER (
        WHERE es_correcta = FALSE
    ),
    COUNT(*) INTO v_correctas,
    v_incorrectas,
    v_total
FROM detalle_evaluacion
WHERE id_evaluacion = p_id_evaluacion;
-- Calcular porcentaje
IF v_total > 0 THEN v_porcentaje := ROUND(
    (v_correctas::NUMERIC / v_total::NUMERIC) * 100,
    2
);
ELSE v_porcentaje := 0;
END IF;
-- Determinar si aprobó (>= 70%)
v_aprobado := v_porcentaje >= 70;
-- Determinar estado
IF v_aprobado THEN v_estado := 'Aprobada';
ELSE v_estado := 'Reprobada';
END IF;
-- Actualizar la evaluación
UPDATE evaluaciones
SET preguntas_correctas = v_correctas,
    preguntas_incorrectas = v_incorrectas,
    preguntas_totales = v_total,
    puntaje_total = v_correctas,
    porcentaje = v_porcentaje,
    aprobado = v_aprobado,
    estado = v_estado,
    fecha_finalizacion = CURRENT_TIMESTAMP
WHERE id_evaluacion = p_id_evaluacion;
-- Retornar resultados
RETURN QUERY
SELECT v_total,
    v_correctas,
    v_incorrectas,
    v_porcentaje,
    v_aprobado,
    v_estado;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION calcular_resultado_evaluacion(INTEGER) IS 'Calcula y actualiza el resultado de una evaluación basándose en las respuestas registradas';
-- ===========================================================
-- Mensaje de confirmación
-- ===========================================================
SELECT 'Esquema de base de datos creado exitosamente' AS status,
    '4 tablas principales creadas' AS detalle1,
    '2 vistas creadas' AS detalle2,
    '1 función de cálculo creada' AS detalle3;