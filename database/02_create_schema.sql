-- ===========================================================
-- Script: 02_create_schema.sql
-- Purpose: Create tables for ISO 27001 Certification System
-- Version: 1.1 (Fixed)
-- Date: 2026-01-20
-- ===========================================================

-- Limpiar tablas existentes para asegurar esquema limpio
DROP TABLE IF EXISTS detalle_evaluacion CASCADE;
DROP TABLE IF EXISTS evaluaciones CASCADE;
DROP TABLE IF EXISTS banco_preguntas CASCADE;
DROP TABLE IF EXISTS usuarios CASCADE;
DROP TABLE IF EXISTS sesiones_evaluacion CASCADE;

-- Tabla: usuarios
CREATE TABLE usuarios (
    id_usuario SERIAL PRIMARY KEY,
    nombre_completo VARCHAR(200) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    organizacion VARCHAR(200),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE,
    password_hash VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    last_login TIMESTAMP,
    CONSTRAINT chk_email_format CHECK (
        email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    )
);

-- Tabla: banco_preguntas
CREATE TABLE banco_preguntas (
    id_pregunta SERIAL PRIMARY KEY,
    dominio VARCHAR(100) NOT NULL,
    numero_pregunta INTEGER NOT NULL UNIQUE,
    pregunta TEXT NOT NULL,
    opcion_a TEXT NOT NULL,
    opcion_b TEXT NOT NULL,
    opcion_c TEXT NOT NULL,
    opcion_d TEXT NOT NULL,
    respuesta_correcta CHAR(1) NOT NULL,
    retroalimentacion TEXT, -- Removido NOT NULL
    retroalimentacion_a TEXT,
    retroalimentacion_b TEXT,
    retroalimentacion_c TEXT,
    retroalimentacion_d TEXT,
    referencia_norma VARCHAR(50),
    nivel_dificultad VARCHAR(20) DEFAULT 'Medio',
    activa BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_respuesta_correcta CHECK (respuesta_correcta IN ('A', 'B', 'C', 'D'))
);

COMMENT ON COLUMN banco_preguntas.respuesta_correcta IS 'Letra de la opción correcta (A, B, C, o D)';

-- Tabla: evaluaciones
CREATE TABLE evaluaciones (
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
    observaciones TEXT
);

-- Tabla: detalle_evaluacion
CREATE TABLE detalle_evaluacion (
    id_detalle SERIAL PRIMARY KEY,
    id_evaluacion INTEGER NOT NULL REFERENCES evaluaciones(id_evaluacion) ON DELETE CASCADE,
    id_pregunta INTEGER NOT NULL REFERENCES banco_preguntas(id_pregunta),
    respuesta_usuario CHAR(1),
    es_correcta BOOLEAN,
    tiempo_respuesta_segundos INTEGER,
    fecha_respuesta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uq_evaluacion_pregunta UNIQUE (id_evaluacion, id_pregunta)
);

-- Tabla: sesiones_evaluacion (Added here to integrate migration)
CREATE TABLE sesiones_evaluacion (
    id_sesion SERIAL PRIMARY KEY,
    id_evaluacion INTEGER UNIQUE NOT NULL REFERENCES evaluaciones(id_evaluacion) ON DELETE CASCADE,
    inicio_timer TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tiempo_restante_segundos INTEGER DEFAULT 7200,
    esta_activa BOOLEAN DEFAULT TRUE,
    pregunta_actual INTEGER DEFAULT 1,
    ip_address VARCHAR(45),
    user_agent VARCHAR(255)
);

-- Vistas y Funciones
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
    e.duracion_minutos
FROM evaluaciones e
    INNER JOIN usuarios u ON e.id_usuario = u.id_usuario;

-- Note: Other views and functions are created in subsequent scripts
SELECT 'Esquema recreado exitosamente' as status;