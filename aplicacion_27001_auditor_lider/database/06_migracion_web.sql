-- Script de migración: Agregar columnas y tabla para portal web
-- Ejecutar en base de datos iso27001_certification
-- Agregar columnas a tabla usuarios
ALTER TABLE usuarios
ADD COLUMN IF NOT EXISTS password_hash VARCHAR(255),
    ADD COLUMN IF NOT EXISTS is_active BOOLEAN DEFAULT TRUE,
    ADD COLUMN IF NOT EXISTS last_login TIMESTAMP;
-- Crear tabla sesiones_evaluacion
CREATE TABLE IF NOT EXISTS sesiones_evaluacion (
    id_sesion SERIAL PRIMARY KEY,
    id_evaluacion INTEGER UNIQUE NOT NULL REFERENCES evaluaciones(id_evaluacion) ON DELETE CASCADE,
    inicio_timer TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tiempo_restante_segundos INTEGER DEFAULT 7200,
    esta_activa BOOLEAN DEFAULT TRUE,
    pregunta_actual INTEGER DEFAULT 1,
    ip_address VARCHAR(45),
    user_agent VARCHAR(255)
);
CREATE INDEX IF NOT EXISTS idx_sesiones_evaluacion_id ON sesiones_evaluacion(id_evaluacion);
CREATE INDEX IF NOT EXISTS idx_sesiones_activa ON sesiones_evaluacion(esta_activa);
-- Mensaje de confirmación
SELECT 'Migración completada: Tablas preparadas para portal web' AS status;