-- Migraciones para Sistema v2.0
-- Nuevas tablas y mejoras
-- Tabla para validación de unicidad de preguntas
CREATE TABLE IF NOT EXISTS preguntas_hash (
    id_hash SERIAL PRIMARY KEY,
    id_pregunta INTEGER REFERENCES banco_preguntas(id_pregunta) ON DELETE CASCADE,
    hash_pregunta VARCHAR(32) UNIQUE NOT NULL,
    hash_texto VARCHAR(32) NOT NULL,
    fecha_calculo TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(hash_pregunta)
);
CREATE INDEX idx_hash_pregunta ON preguntas_hash(hash_pregunta);
CREATE INDEX idx_hash_texto ON preguntas_hash(hash_texto);
-- Tabla de importaciones CSV
CREATE TABLE IF NOT EXISTS importaciones_csv (
    id_importacion SERIAL PRIMARY KEY,
    nombre_archivo VARCHAR(500) NOT NULL,
    fecha_importacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    id_usuario INTEGER REFERENCES usuarios(id_usuario),
    total_preguntas INTEGER DEFAULT 0,
    preguntas_nuevas INTEGER DEFAULT 0,
    preguntas_duplicadas INTEGER DEFAULT 0,
    preguntas_errores INTEGER DEFAULT 0,
    log_importacion TEXT,
    backup_creado BOOLEAN DEFAULT false,
    ruta_backup VARCHAR(1000)
);
-- Tabla de documentos de la biblioteca
CREATE TABLE IF NOT EXISTS documentos (
    id_documento SERIAL PRIMARY KEY,
    titulo VARCHAR(500) NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    -- normas, guias, material, plantillas
    tipo_archivo VARCHAR(50),
    -- pdf, docx, xlsx, md
    ruta_archivo VARCHAR(1000) NOT NULL,
    descripcion TEXT,
    tags TEXT [],
    fecha_subida TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tamano_bytes BIGINT,
    vistas INTEGER DEFAULT 0,
    descargas INTEGER DEFAULT 0,
    subido_por INTEGER REFERENCES usuarios(id_usuario)
);
CREATE INDEX idx_documentos_categoria ON documentos(categoria);
CREATE INDEX idx_documentos_tags ON documentos USING GIN(tags);
-- Tabla de favoritos de documentos por usuario
CREATE TABLE IF NOT EXISTS documentos_favoritos (
    id_usuario INTEGER REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
    id_documento INTEGER REFERENCES documentos(id_documento) ON DELETE CASCADE,
    fecha_marcado TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_usuario, id_documento)
);
-- Tabla de información sobre ISOs
CREATE TABLE IF NOT EXISTS isos_info (
    codigo_iso VARCHAR(20) PRIMARY KEY,
    nombre VARCHAR(500) NOT NULL,
    titulo VARCHAR(1000),
    descripcion TEXT,
    certificable BOOLEAN DEFAULT false,
    fecha_version DATE,
    contenido_html TEXT,
    orden_visualizacion INTEGER DEFAULT 0
);
-- Insertar ISOs principales
INSERT INTO isos_info (
        codigo_iso,
        nombre,
        titulo,
        certificable,
        orden_visualizacion
    )
VALUES (
        '27001',
        'ISO/IEC 27001:2022',
        'Requisitos del SGSI',
        true,
        1
    ),
    (
        '27002',
        'ISO/IEC 27002:2022',
        'Controles de Seguridad',
        false,
        2
    ),
    (
        '27005',
        'ISO/IEC 27005:2022',
        'Gestión de Riesgos',
        false,
        3
    ),
    (
        '19011',
        'ISO 19011:2018',
        'Auditoría de Sistemas de Gestión',
        false,
        4
    ),
    (
        '31000',
        'ISO 31000:2018',
        'Gestión de Riesgos',
        false,
        5
    ) ON CONFLICT (codigo_iso) DO NOTHING;
-- Tabla de actividad del sistema (logs)
CREATE TABLE IF NOT EXISTS actividad_sistema (
    id_actividad SERIAL PRIMARY KEY,
    tipo_actividad VARCHAR(100),
    -- login, upload_csv, backup, etc
    id_usuario INTEGER REFERENCES usuarios(id_usuario),
    descripcion TEXT,
    metadata JSONB,
    ip_address INET,
    fecha_actividad TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_actividad_tipo ON actividad_sistema(tipo_actividad);
CREATE INDEX idx_actividad_usuario ON actividad_sistema(id_usuario);
CREATE INDEX idx_actividad_fecha ON actividad_sistema(fecha_actividad);
-- Mejoras en tabla de evaluaciones
ALTER TABLE evaluaciones
ADD COLUMN IF NOT EXISTS ip_inicio INET;
ALTER TABLE evaluaciones
ADD COLUMN IF NOT EXISTS navegador VARCHAR(500);
-- Función para calcular hash de pregunta
CREATE OR REPLACE FUNCTION calcular_hash_pregunta() RETURNS TRIGGER AS $$ BEGIN
INSERT INTO preguntas_hash (id_pregunta, hash_pregunta, hash_texto)
VALUES (
        NEW.id_pregunta,
        MD5(
            NEW.pregunta || NEW.opcion_a || NEW.opcion_b || NEW.opcion_c || NEW.opcion_d
        ),
        MD5(NEW.pregunta)
    ) ON CONFLICT (hash_pregunta) DO NOTHING;
RETURN NEW;
END;
$$ LANGUAGE plpgsql;
-- Trigger para calcular hash automáticamente
DROP TRIGGER IF EXISTS trigger_hash_pregunta ON banco_preguntas;
CREATE TRIGGER trigger_hash_pregunta
AFTER
INSERT
    OR
UPDATE ON banco_preguntas FOR EACH ROW EXECUTE FUNCTION calcular_hash_pregunta();
-- Vista de estadísticas de cuestionarios
CREATE OR REPLACE VIEW vista_stats_cuestionarios AS
SELECT dominio,
    nivel_dificultad,
    COUNT(*) as total_preguntas,
    SUM(
        CASE
            WHEN activa THEN 1
            ELSE 0
        END
    ) as preguntas_activas
FROM banco_preguntas
GROUP BY dominio,
    nivel_dificultad;
-- Comentarios en tablas
COMMENT ON TABLE preguntas_hash IS 'Hashes MD5 para validación de unicidad de preguntas';
COMMENT ON TABLE importaciones_csv IS 'Log de importaciones de cuestionarios desde CSV';
COMMENT ON TABLE documentos IS 'Biblioteca de documentos del sistema';
COMMENT ON TABLE isos_info IS 'Información educativa sobre normas ISO';
COMMENT ON TABLE actividad_sistema IS 'Log de actividad del sistema para auditoría';