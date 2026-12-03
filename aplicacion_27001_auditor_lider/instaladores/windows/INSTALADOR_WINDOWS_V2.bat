@echo off
REM ============================================================================
REM INSTALADOR WINDOWS v2.0 - Sistema ISO 27001
REM Instalación completa con migración automática desde v1.0
REM ============================================================================

echo.
echo ================================================================================
echo  SISTEMA ISO 27001:2022 - INSTALADOR v2.0
echo  Para Windows 10/11 - 64 bits
echo ================================================================================
echo.

REM Verificar privilegios de administrador
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Este script requiere privilegios de Administrador
    pause
    exit /b 1
)

echo [1/12] Verificando sistema...
cd /d "%~dp0..\..\"

REM Verificar si existe instalación v1.0
if exist "run.py" (
    echo [INFO] Detectada instalación v1.0
    set MIGRATION=true
) else (
    set MIGRATION=false
)

REM Resto del instalador similar a v1 pero apuntando a aplicacion_27001_auditor_lider
echo [2/12] Instalando Chocolatey...
where choco >nul 2>&1 || powershell -Command "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"

echo [3/12] Instalando PostgreSQL...
where psql >nul 2>&1 || choco install postgresql17 -y

echo [4/12] Instalando Python 3.12...
where python >nul 2>&1 || choco install python --version=3.12.0 -y

echo [5/12] Creando base de datos...
set PGPASSWORD=postgres
psql -U postgres -lqt | find "iso27001_certification" >nul || psql -U postgres -c "CREATE DATABASE iso27001_certification;"

echo [6/12] Instalando dependencias Python...
cd aplicacion_27001_auditor_lider
python -m pip install -r requirements_web.txt

echo [7/12] Ejecutando migraciones de base de datos...
psql -U postgres -d iso27001_certification -f database\05_migracion_v2.sql

IF "%MIGRATION%"=="true" (
    echo [8/12] Migrando datos desde v1.0...
    python migrar_v1_a_v2.py
) ELSE (
    echo [8/12] Inicializando base de datos...
    python inicializar_web.py
)

echo [9/12] Cargando preguntas...
if exist "banco_3000_preguntas_*.csv" (
    python cargar_desde_csv.py banco_3000_preguntas_*.csv
)

echo [10/12] Configurando servicio Windows...
where nssm >nul 2>&1 || choco install nssm -y
nssm status ISO27001PortalV2 >nul 2>&1 && nssm stop ISO27001PortalV2 && nssm remove ISO27001PortalV2 confirm

for /f "delims=" %%i in ('where python') do set PYTHON_PATH=%%i
nssm install ISO27001PortalV2 "%PYTHON_PATH%" "%CD%\run_production.py"
nssm set ISO27001PortalV2 AppDirectory "%CD%"
nssm set ISO27001PortalV2 DisplayName "Portal ISO 27001:2022 v2.0"
nssm start ISO27001PortalV2

echo [11/12] Configurando firewall...
netsh advfirewall firewall add rule name="ISO27001PortalV2" dir=in action=allow protocol=TCP localport=5013

echo [12/12] ✅ INSTALACIÓN COMPLETADA
echo.
echo ================================================================================
echo  SISTEMA v2.0 INSTALADO CORRECTAMENTE
echo ================================================================================
echo.
echo  URL: http://localhost:5013
echo  Admin: admin@iso27001.com / admin123
echo.
echo  Novedades v2.0:
echo    ✓ Panel de administración avanzado
echo    ✓ Biblioteca de documentos
echo    ✓ Portal educativo ISOs
echo    ✓ Gestión de cuestionarios con validación
echo    ✓ 3000+ preguntas profesionales
echo.
echo ================================================================================
pause
