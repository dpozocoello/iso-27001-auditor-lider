-- ===========================================================
-- Script: 04_funciones_evaluacion.sql
-- Purpose: Additional functions for evaluation management
-- Version: 1.0
-- Date: 2026-01-20
-- ===========================================================
-- ===========================================================
-- Función: obtener_preguntas_evaluacion
-- Descripción: Obtiene 100 preguntas para una evaluación
-- Parámetros: Ninguno (siempre retorna las 100 preguntas activas)
-- ===========================================================
CREATE OR REPLACE FUNCTION obtener_preguntas_evaluacion() RETURNS TABLE(
        id_pregunta INTEGER,
        numero_pregunta INTEGER,
        dominio VARCHAR,
        pregunta TEXT,
        opcion_a TEXT,
        opcion_b TEXT,
        opcion_c TEXT,
        opcion_d TEXT
    ) AS $$ BEGIN RETURN QUERY
SELECT bp.id_pregunta,
    bp.numero_pregunta,
    bp.dominio,
    bp.pregunta,
    bp.opcion_a,
    bp.opcion_b,
    bp.opcion_c,
    bp.opcion_d
FROM banco_preguntas bp
WHERE bp.activa = TRUE
ORDER BY bp.numero_pregunta;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION obtener_preguntas_evaluacion() IS 'Obtiene las 100 preguntas activas para una evaluación';
-- ===========================================================
-- Función: registrar_respuesta
-- Descripción: Registra la respuesta de un usuario a una pregunta
-- ===========================================================
CREATE OR REPLACE FUNCTION registrar_respuesta(
        p_id_evaluacion INTEGER,
        p_id_pregunta INTEGER,
        p_respuesta_usuario CHAR(1),
        p_tiempo_segundos INTEGER DEFAULT NULL
    ) RETURNS BOOLEAN AS $$
DECLARE v_respuesta_correcta CHAR(1);
v_es_correcta BOOLEAN;
BEGIN -- Obtener la respuesta correcta
SELECT respuesta_correcta INTO v_respuesta_correcta
FROM banco_preguntas
WHERE id_pregunta = p_id_pregunta;
-- Validar que la pregunta existe
IF v_respuesta_correcta IS NULL THEN RAISE EXCEPTION 'La pregunta con ID % no existe',
p_id_pregunta;
END IF;
-- Determinar si la respuesta es correcta
v_es_correcta := (p_respuesta_usuario = v_respuesta_correcta);
-- Insertar o actualizar el detalle de evaluación
INSERT INTO detalle_evaluacion (
        id_evaluacion,
        id_pregunta,
        respuesta_usuario,
        es_correcta,
        tiempo_respuesta_segundos
    )
VALUES (
        p_id_evaluacion,
        p_id_pregunta,
        p_respuesta_usuario,
        v_es_correcta,
        p_tiempo_segundos
    ) ON CONFLICT (id_evaluacion, id_pregunta) DO
UPDATE
SET respuesta_usuario = EXCLUDED.respuesta_usuario,
    es_correcta = EXCLUDED.es_correcta,
    tiempo_respuesta_segundos = EXCLUDED.tiempo_respuesta_segundos,
    fecha_respuesta = CURRENT_TIMESTAMP;
RETURN v_es_correcta;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION registrar_respuesta(INTEGER, INTEGER, CHAR, INTEGER) IS 'Registra la respuesta de un usuario y determina si es correcta';
-- ===========================================================
-- Función: iniciar_evaluacion
-- Descripción: Crea una nueva evaluación para un usuario
-- ===========================================================
CREATE OR REPLACE FUNCTION iniciar_evaluacion(p_id_usuario INTEGER) RETURNS INTEGER AS $$
DECLARE v_id_evaluacion INTEGER;
BEGIN -- Insertar nueva evaluación
INSERT INTO evaluaciones (
        id_usuario,
        fecha_evaluacion,
        estado
    )
VALUES (
        p_id_usuario,
        CURRENT_TIMESTAMP,
        'En Progreso'
    )
RETURNING id_evaluacion INTO v_id_evaluacion;
RETURN v_id_evaluacion;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION iniciar_evaluacion(INTEGER) IS 'Inicia una nueva evaluación para un usuario';
-- ===========================================================
-- Función: obtener_retroalimentacion_pregunta
-- Descripción: Obtiene la retroalimentación completa de una pregunta
-- ===========================================================
CREATE OR REPLACE FUNCTION obtener_retroalimentacion_pregunta(p_id_pregunta INTEGER) RETURNS TABLE(
        pregunta TEXT,
        respuesta_correcta CHAR,
        retroalimentacion_general TEXT,
        retro_a TEXT,
        retro_b TEXT,
        retro_c TEXT,
        retro_d TEXT,
        referencia VARCHAR
    ) AS $$ BEGIN RETURN QUERY
SELECT bp.pregunta,
    bp.respuesta_correcta,
    bp.retroalimentacion,
    bp.retroalimentacion_a,
    bp.retroalimentacion_b,
    bp.retroalimentacion_c,
    bp.retroalimentacion_d,
    bp.referencia_norma
FROM banco_preguntas bp
WHERE bp.id_pregunta = p_id_pregunta;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION obtener_retroalimentacion_pregunta(INTEGER) IS 'Obtiene toda la retroalimentación de una pregunta';
-- ===========================================================
-- Función: obtener_detalle_evaluacion_completo
-- Descripción: Obtiene el detalle completo de una evaluación para generar reporte
-- ===========================================================
CREATE OR REPLACE FUNCTION obtener_detalle_evaluacion_completo(p_id_evaluacion INTEGER) RETURNS TABLE(
        numero_pregunta INTEGER,
        dominio VARCHAR,
        pregunta TEXT,
        opcion_a TEXT,
        opcion_b TEXT,
        opcion_c TEXT,
        opcion_d TEXT,
        respuesta_correcta CHAR,
        respuesta_usuario CHAR,
        es_correcta BOOLEAN,
        retroalimentacion TEXT,
        retroalimentacion_a TEXT,
        retroalimentacion_b TEXT,
        retroalimentacion_c TEXT,
        retroalimentacion_d TEXT,
        referencia_norma VARCHAR
    ) AS $$ BEGIN RETURN QUERY
SELECT bp.numero_pregunta,
    bp.dominio,
    bp.pregunta,
    bp.opcion_a,
    bp.opcion_b,
    bp.opcion_c,
    bp.opcion_d,
    bp.respuesta_correcta,
    de.respuesta_usuario,
    de.es_correcta,
    bp.retroalimentacion,
    bp.retroalimentacion_a,
    bp.retroalimentacion_b,
    bp.retroalimentacion_c,
    bp.retroalimentacion_d,
    bp.referencia_norma
FROM detalle_evaluacion de
    INNER JOIN banco_preguntas bp ON de.id_pregunta = bp.id_pregunta
WHERE de.id_evaluacion = p_id_evaluacion
ORDER BY bp.numero_pregunta;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION obtener_detalle_evaluacion_completo(INTEGER) IS 'Obtiene el detalle completo de una evaluación para generación de reportes PDF';
-- ===========================================================
-- Función: estadisticas_por_dominio
-- Descripción: Calcula estadísticas de una evaluación por dominio
-- ===========================================================
CREATE OR REPLACE FUNCTION estadisticas_por_dominio(p_id_evaluacion INTEGER) RETURNS TABLE(
        dominio VARCHAR,
        total_preguntas INTEGER,
        correctas INTEGER,
        porcentaje NUMERIC
    ) AS $$ BEGIN RETURN QUERY
SELECT bp.dominio,
    COUNT(*)::INTEGER AS total_preguntas,
    SUM(
        CASE
            WHEN de.es_correcta THEN 1
            ELSE 0
        END
    )::INTEGER AS correctas,
    ROUND(
        (
            SUM(
                CASE
                    WHEN de.es_correcta THEN 1
                    ELSE 0
                END
            )::NUMERIC / COUNT(*)
        ) * 100,
        2
    ) AS porcentaje
FROM detalle_evaluacion de
    INNER JOIN banco_preguntas bp ON de.id_pregunta = bp.id_pregunta
WHERE de.id_evaluacion = p_id_evaluacion
GROUP BY bp.dominio
ORDER BY bp.dominio;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION estadisticas_por_dominio(INTEGER) IS 'Calcula estadísticas de rendimiento por dominio ISO 27001 para una evaluación';
-- ===========================================================
-- Función: finalizar_evaluacion
-- Descripción: Finaliza una evaluación y calcula resultados
-- ===========================================================
CREATE OR REPLACE FUNCTION finalizar_evaluacion(p_id_evaluacion INTEGER) RETURNS TABLE(
        evaluacion_id INTEGER,
        preguntas_correctas INTEGER,
        preguntas_totales INTEGER,
        porcentaje NUMERIC,
        aprobado BOOLEAN,
        estado VARCHAR
    ) AS $$
DECLARE v_inicio TIMESTAMP;
v_duracion INTEGER;
BEGIN -- Obtener fecha de inicio para calcular duración
SELECT fecha_evaluacion INTO v_inicio
FROM evaluaciones
WHERE id_evaluacion = p_id_evaluacion;
-- Calcular duración en minutos
v_duracion := EXTRACT(
    EPOCH
    FROM (CURRENT_TIMESTAMP - v_inicio)
) / 60;
-- Actualizar duración
UPDATE evaluaciones
SET duracion_minutos = v_duracion
WHERE id_evaluacion = p_id_evaluacion;
-- Calcular resultados usando la función existente
RETURN QUERY
SELECT p_id_evaluacion,
    r.correctas,
    r.total_preguntas,
    r.porcentaje,
    r.aprobado,
    r.estado
FROM calcular_resultado_evaluacion(p_id_evaluacion) r;
END;
$$ LANGUAGE plpgsql;
COMMENT ON FUNCTION finalizar_evaluacion(INTEGER) IS 'Finaliza una evaluación, calcula duración y resultados finales';
-- ===========================================================
-- Mensaje de confirmación
-- ===========================================================
SELECT 'Funciones de evaluación creadas exitosamente' AS status,
    '7 funciones creadas' AS cantidad,
    'Listas para uso en aplicación y generación de reportes' AS detalle;