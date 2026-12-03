@echo off
REM ============================================================================
REM Script de inicio del portal ISO 27001 (para Task Scheduler o Startup)
REM ============================================================================

REM Cambiar al directorio del script
cd /d "%~dp0"

REM Configurar variables de entorno
set FLASK_ENV=production
set PYTHONUNBUFFERED=1

REM Esperar un momento para que el sistema termine de iniciar
timeout /t 10 /nobreak >nul

REM Crear directorio de logs si no existe
if not exist "logs" mkdir logs

REM Iniciar aplicación y redirigir logs
echo Iniciando Portal ISO 27001:2022 - %date% %time% >> logs\startup.log

REM Abrir navegador
start http://localhost:5013

REM Opción 1: Usar Flask directamente (desarrollo/pruebas)
REM python run.py >> logs\flask.log 2>&1

REM Opción 2: Usar Waitress (servidor WSGI para Windows)
python -c "from waitress import serve; from app import create_app; serve(create_app(), host='0.0.0.0', port=5013)" >> logs\waitress.log 2>&1

REM Si falla, registrar error
if %errorLevel% neq 0 (
    echo ERROR al iniciar portal - %date% %time% >> logs\startup_error.log
)
