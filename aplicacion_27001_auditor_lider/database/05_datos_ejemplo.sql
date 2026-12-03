-- ===========================================================
-- Script: 05_datos_ejemplo.sql
-- Purpose: Sample data for testing the certification system
-- Version: 1.0
-- Date: 2026-01-20
-- ===========================================================
-- ===========================================================
-- Insertar usuarios de ejemplo
-- ===========================================================
INSERT INTO usuarios (nombre_completo, email, organizacion)
VALUES (
        'Diego Javier Pozo Coello',
        'diego.pozo@ejemplo.com',
        'Ministerio del Ambiente'
    ),
    (
        'María González López',
        'maria.gonzalez@ejemplo.com',
        'Consultora TechSec'
    ),
    (
        'Carlos Rodríguez Mendez',
        'carlos.rodriguez@ejemplo.com',
        'Banco Nacional'
    );
-- ===========================================================
-- Crear evaluación de ejemplo con resultado aprobatorio
-- ===========================================================
-- Iniciar evaluación para Diego Pozo
INSERT INTO evaluaciones (id_usuario, fecha_evaluacion, estado)
VALUES (1, '2026-01-20 10:00:00', 'En Progreso');
-- Simulamos respuestas para las primeras 100 preguntas
-- Para demostración: Diego tiene 75% de aciertos (aprobado)
-- Esta es una simulación. En producción, las respuestas se registrarían
-- mediante la función registrar_respuesta()
-- Respuestas correctas para preguntas 1-10 (Contexto y Liderazgo) - 8 correctas
INSERT INTO detalle_evaluacion (
        id_evaluacion,
        id_pregunta,
        respuesta_usuario,
        es_correcta
    )
VALUES (1, 1, 'B', TRUE),
    -- Correcta
    (1, 2, 'B', TRUE),
    -- Correcta
    (1, 3, 'B', TRUE),
    -- Correcta
    (1, 4, 'A', TRUE),
    -- Correcta
    (1, 5, 'C', TRUE),
    -- Correcta
    (1, 6, 'D', TRUE),
    -- Correcta
    (1, 7, 'A', FALSE),
    -- Incorrecta (correcta es B)
    (1, 8, 'D', TRUE),
    -- Correcta
    (1, 9, 'B', TRUE),
    -- Correcta
    (1, 10, 'C', FALSE);
-- Incorrecta (correcta es B)
-- Respuesta para pregunta 11 (Planificación) - correcta
INSERT INTO detalle_evaluacion (
        id_evaluacion,
        id_pregunta,
        respuesta_usuario,
        es_correcta
    )
VALUES (1, 11, 'B', TRUE);
-- Finalizar y calcular resultado de la evaluación
SELECT *
FROM finalizar_evaluacion(1);
-- ===========================================================
-- Crear evaluación de ejemplo con resultado reprobatorio
-- ===========================================================
-- Iniciar evaluación para María González
INSERT INTO evaluaciones (id_usuario, fecha_evaluacion, estado)
VALUES (2, '2026-01-19 14:00:00', 'En Progreso');
-- Simulamos respuestas con solo 60% de aciertos (reprobado)
INSERT INTO detalle_evaluacion (
        id_evaluacion,
        id_pregunta,
        respuesta_usuario,
        es_correcta
    )
VALUES (2, 1, 'A', FALSE),
    -- Incorrecta
    (2, 2, 'B', TRUE),
    -- Correcta
    (2, 3, 'B', TRUE),
    -- Correcta
    (2, 4, 'B', FALSE),
    -- Incorrecta
    (2, 5, 'C', TRUE),
    -- Correcta
    (2, 6, 'C', FALSE),
    -- Incorrecta
    (2, 7, 'B', TRUE),
    -- Correcta
    (2, 8, 'D', TRUE),
    -- Correcta
    (2, 9, 'A', FALSE),
    -- Incorrecta
    (2, 10, 'B', TRUE),
    -- Correcta
    (2, 11, 'B', TRUE);
-- Correcta
-- Finalizar evaluación
SELECT *
FROM finalizar_evaluacion(2);
-- ===========================================================
-- Consultas de verificación
-- ===========================================================
-- Ver resumen de evaluaciones
SELECT *
FROM v_resumen_evaluaciones;
-- Ver estadísticas por dominio para evaluación 1
SELECT *
FROM estadisticas_por_dominio(1);
-- Ver detalle completo de evaluación 1 (primeras 5 preguntas)
SELECT numero_pregunta,
    pregunta,
    respuesta_correcta,
    respuesta_usuario,
    es_correcta
FROM obtener_detalle_evaluacion_completo(1)
LIMIT 5;
-- ===========================================================
-- Mensaje de confirmación
-- ===========================================================
SELECT 'Datos de ejemplo insertados exitosamente' AS status,
    '3 usuarios creados' AS usuarios,
    '2 evaluaciones de ejemplo (1 aprobada, 1 reprobada)' AS evaluaciones;