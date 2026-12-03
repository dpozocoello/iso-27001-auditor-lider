-- =====================================================
-- Script: 01_create_database.sql
-- Purpose: Create the ISO 27001 Certification Database
-- Version: 1.0
-- Date: 2026-01-20
-- =====================================================
-- Nota: Este script debe ejecutarse conectado a la base de datos 'postgres'
-- o a otra base de datos existente, NO a iso27001_certification
-- Verificar si la base de datos ya existe y eliminarla si es necesario
-- ADVERTENCIA: Esto eliminará TODOS los datos existentes
-- Comentar las siguientes líneas si desea conservar datos existentes
DROP DATABASE IF EXISTS iso27001_certification;
-- Crear la base de datos
CREATE DATABASE iso27001_certification WITH OWNER = postgres ENCODING = 'UTF8' LC_COLLATE = 'Spanish_Spain.1252' LC_CTYPE = 'Spanish_Spain.1252' TABLESPACE = pg_default CONNECTION
LIMIT = -1;
COMMENT ON DATABASE iso27001_certification IS 'Base de datos para el sistema de certificación ISO 27001:2022 - Auditor Líder';
-- Conectar a la nueva base de datos para configuraciones adicionales
\ c iso27001_certification -- Mensaje de confirmación
SELECT 'Base de datos iso27001_certification creada exitosamente' AS status;