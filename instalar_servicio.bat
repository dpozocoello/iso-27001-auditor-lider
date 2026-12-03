@echo off
REM ============================================================================
REM Script para instalar el portal ISO 27001 como servicio de Windows
REM usando NSSM (Non-Sucking Service Manager)
REM ============================================================================

echo.
echo ========================================================================
echo  INSTALACION DE SERVICIO WINDOWS - Portal ISO 27001:2022
echo ========================================================================
echo.

REM Verificar si se ejecuta como administrador
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: Este script debe ejecutarse como Administrador
    echo.
    echo Haz clic derecho en el archivo y selecciona "Ejecutar como administrador"
    echo.
    pause
    exit /b 1
)

echo [1/5] Verificando NSSM (Non-Sucking Service Manager)...
echo.

REM Verificar si NSSM está instalado
where nssm >nul 2>&1
if %errorLevel% neq 0 (
    echo NSSM no esta instalado. Descargandolo...
    echo.
    
    REM Crear directorio temporal
    if not exist "%TEMP%\nssm" mkdir "%TEMP%\nssm"
    
    echo Descarga NSSM manualmente desde: https://nssm.cc/download
    echo O instala con chocolatey: choco install nssm
    echo.
    echo Despues de instalar NSSM, ejecuta este script nuevamente.
    pause
    exit /b 1
)

echo NSSM encontrado: 
nssm version
echo.

echo [2/5] Configurando rutas del proyecto...
echo.

REM Ruta del proyecto (ajustar si es necesario)
set PROJECT_DIR=%~dp0
set PYTHON_EXE=python.exe
set SCRIPT_FILE=%PROJECT_DIR%run_production.py

echo Directorio del proyecto: %PROJECT_DIR%
echo Script Python: %SCRIPT_FILE%
echo.

REM Verificar que el script existe
if not exist "%SCRIPT_FILE%" (
    echo ERROR: No se encuentra run.py en %SCRIPT_FILE%
    pause
    exit /b 1
)

echo [3/5] Deteniendo servicio existente (si existe)...
echo.
nssm stop ISO27001Portal_v1.3 >nul 2>&1
nssm remove ISO27001Portal_v1.3 confirm >nul 2>&1
echo.

echo [4/5] Instalando servicio ISO27001Portal_v1.3...
echo.

REM Instalar servicio
nssm install ISO27001Portal_v1.3 "%PYTHON_EXE%" "%SCRIPT_FILE%"

REM Configurar directorio de trabajo
nssm set ISO27001Portal_v1.3 AppDirectory "%PROJECT_DIR%"

REM Configurar descripción
nssm set ISO27001Portal_v1.3 Description "Portal Web de Certificacion ISO 27001:2022 Lead Auditor"

REM Configurar modo de inicio (automático)
nssm set ISO27001Portal_v1.3 Start SERVICE_AUTO_START

REM Configurar reinicio en caso de fallo
nssm set ISO27001Portal_v1.3 AppStopMethodSkip 0
nssm set ISO27001Portal_v1.3 AppRestartDelay 5013

REM Configurar logs
set LOG_DIR=%PROJECT_DIR%logs
if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

nssm set ISO27001Portal_v1.3 AppStdout "%LOG_DIR%\service_output.log"
nssm set ISO27001Portal_v1.3 AppStderr "%LOG_DIR%\service_error.log"

echo.
echo [5/5] Iniciando servicio...
echo.

nssm start ISO27001Portal_v1.3

timeout /t 3 /nobreak >nul

REM Verificar estado
nssm status ISO27001Portal_v1.3

echo.
echo ========================================================================
echo  INSTALACION COMPLETADA
echo ========================================================================
echo.
echo El servicio "ISO27001Portal_v1.3" ha sido instalado y esta ejecutandose.
echo.
echo El portal estara disponible en: http://localhost:5013
echo.
echo El servicio se iniciara automaticamente al arrancar Windows.
echo.
echo Comandos utiles:
echo   - Ver estado:    nssm status ISO27001Portal_v1.3
echo   - Detener:       nssm stop ISO27001Portal_v1.3
echo   - Reiniciar:     nssm restart ISO27001Portal_v1.3
echo   - Desinstalar:   nssm remove ISO27001Portal_v1.3 confirm
echo.
echo Logs disponibles en: %LOG_DIR%
echo.
pause
