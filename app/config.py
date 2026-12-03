"""
Archivo de configuración de la aplicación Flask
"""
import os
import sys
from datetime import timedelta

# Ruta base del proyecto
basedir = os.path.abspath(os.path.dirname(__file__))

if getattr(sys, 'frozen', False):
    _default_resultados_dir = os.path.join(
        os.environ.get('LOCALAPPDATA', os.path.dirname(sys.executable)),
        'ISO27001_Portal',
        'resultados',
    )
else:
    _default_resultados_dir = os.path.join(os.path.dirname(basedir), 'resultados')

class Config:
    """Configuración base"""
    
    # Secret key para sesiones (cambiar en producción)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-iso27001-2022-change-in-production'
    
    # Base de datos PostgreSQL
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'postgresql://postgres:root123@localhost:5432/iso27001_certification_v1_2'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Sesiones
    PERMANENT_SESSION_LIFETIME = timedelta(hours=2)
    SESSION_COOKIE_SECURE = False  # Cambiar a True en producción con HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Directorio para PDFs
    RESULTADOS_DIR = _default_resultados_dir
    
    # Evaluación Auditor Líder
    TIEMPO_EVALUACION_MINUTOS = 120
    PREGUNTAS_TOTALES = 100
    PORCENTAJE_APROBACION = 70

    # Evaluación ISO 27001 Foundation (I27001F™)
    FOUNDATION_TIEMPO_MINUTOS = 60
    FOUNDATION_PREGUNTAS_TOTALES = 40
    FOUNDATION_PORCENTAJE_APROBACION = 70
    
    # WTForms CSRF
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = None  # Sin límite de tiempo para el token CSRF

class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True

# Diccionario de configuraciones
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
