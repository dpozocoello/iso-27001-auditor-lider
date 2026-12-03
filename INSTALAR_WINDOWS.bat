@echo off
REM ============================================================================
REM INSTALADOR COMPLETO ISO 27001:2022 - WINDOWS
REM Instala todo automáticamente: PostgreSQL, Python, dependencias, 2000 preguntas
REM ============================================================================

setlocal enabledelayedexpansion

echo.
echo ================================================================================
echo  INSTALADOR COMPLETO - SISTEMA ISO 27001:2022 CERTIFICATION
echo  Para Windows 10/11 - 64 bits
echo ================================================================================
echo.

REM Verificar privilegios de administrador
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [ERROR] Este script requiere privilegios de Administrador
    echo Por favor, ejecutar como Administrador
    pause
    exit /b 1
)

echo [1/10] Verificando sistema...
echo.

REM Verificar arquitectura
if not "%PROCESSOR_ARCHITECTURE%"=="AMD64" (
    echo [ERROR] Este instalador requiere Windows 64-bit
    pause
    exit /b 1
)

REM ============================================================================
REM PASO 2: INSTALAR CHOCOLATEY (Gestor de paquetes)
REM ============================================================================

echo [2/10] Instalando Chocolatey (gestor de paquetes)...
echo.

where choco >nul 2>&1
if %errorLevel% neq 0 (
    echo Instalando Chocolatey...
    powershell -NoProfile -ExecutionPolicy Bypass -Command "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
    
    REM Refrescar PATH
    call refreshenv
) else (
    echo Chocolatey ya esta instalado
)

echo.

REM ============================================================================
REM PASO 3: INSTALAR POSTGRESQL
REM ============================================================================

echo [3/10] Instalando PostgreSQL 17...
echo.

where psql >nul 2>&1
if %errorLevel% neq 0 (
    echo Instalando PostgreSQL...
    choco install postgresql17 --params '/Password:postgres /Port:5432' -y
    
    REM Esperar a que PostgreSQL inicie
    timeout /t 10 /nobreak
) else (
    echo PostgreSQL ya esta instalado
)

echo.

REM ============================================================================
REM PASO 4: INSTALAR PYTHON
REM ============================================================================

echo [4/10] Instalando Python 3.12...
echo.

where python >nul 2>&1
if %errorLevel% neq 0 (
    echo Instalando Python...
    choco install python --version=3.12.0 -y
    
    REM Refrescar PATH
    call refreshenv
) else (
    echo Python ya esta instalado
    python --version
)

echo.

REM ============================================================================
REM PASO 5: CREAR BASE DE DATOS
REM ============================================================================

echo [5/10] Creando base de datos...
echo.

REM Configurar variable de entorno para psql
set PGPASSWORD=postgres

REM Verificar si la base de datos ya existe
psql -U postgres -lqt | find "iso27001_certification" >nul
if %errorLevel% neq 0 (
    echo Creando base de datos iso27001_certification...
    psql -U postgres -c "CREATE DATABASE iso27001_certification;"
) else (
    echo Base de datos ya existe
)

echo.

REM ============================================================================
REM PASO 6: INSTALAR DEPENDENCIAS PYTHON
REM ============================================================================

echo [6/10] Instalando dependencias Python...
echo.

cd /d "%~dp0"

if exist requirements_web.txt (
    python -m pip install --upgrade pip
    python -m pip install -r requirements_web.txt
) else (
    echo [ERROR] No se encuentra requirements_web.txt
    pause
    exit /b 1
)

echo.

REM ============================================================================
REM PASO 7: INICIALIZAR BASE DE DATOS Y ESTRUCTURA
REM ============================================================================

echo [7/10] Inicializando base de datos...
echo.

if exist inicializar_web.py (
    python inicializar_web.py
) else (
    echo [ERROR] No se encuentra inicializar_web.py
    pause
    exit /b 1
)

echo.

REM ============================================================================
REM PASO 8: CARGAR 2000+ PREGUNTAS
REM ============================================================================

echo [8/10] Cargando 2000+ preguntas profesionales...
echo.

if exist agregar_hasta_2000.py (
    python agregar_hasta_2000.py
) else (
    echo [ADVERTENCIA] No se encuentra agregar_hasta_2000.py
    echo Cargando preguntas base...
    if exist cargar_preguntas.py (
        python cargar_preguntas.py
    )
)

echo.

REM ============================================================================
REM PASO 9: INSTALAR COMO SERVICIO DE WINDOWS
REM ============================================================================

echo [9/10] Configurando servicio de Windows...
echo.

where nssm >nul 2>&1
if %errorLevel% neq 0 (
    echo Instalando NSSM...
    choco install nssm -y
    call refreshenv
)

REM Verificar si el servicio ya existe
nssm status ISO27001Portal >nul 2>&1
if %errorLevel% equ 0 (
    echo Servicio ya existe, reconfigurando...
    nssm stop ISO27001Portal
    nssm remove ISO27001Portal confirm
)

echo Instalando servicio ISO27001Portal...

REM Obtener ruta de Python
for /f "delims=" %%i in ('where python') do set PYTHON_PATH=%%i

REM Instalar servicio
nssm install ISO27001Portal "%PYTHON_PATH%" "%~dp0run_production.py"
nssm set ISO27001Portal AppDirectory "%~dp0"
nssm set ISO27001Portal DisplayName "Portal ISO 27001:2022 Certification"
nssm set ISO27001Portal Description "Sistema de certificacion ISO 27001:2022 Lead Auditor"
nssm set ISO27001Portal Start SERVICE_AUTO_START
nssm set ISO27001Portal AppStdout "%~dp0logs\service_output.log"
nssm set ISO27001Portal AppStderr "%~dp0logs\service_error.log"

REM Iniciar servicio
nssm start ISO27001Portal

echo.

REM ============================================================================
REM PASO 10: CONFIGURAR FIREWALL
REM ============================================================================

echo [10/10] Configurando firewall...
echo.

netsh advfirewall firewall show rule name="ISO27001Portal" >nul 2>&1
if %errorLevel% neq 0 (
    netsh advfirewall firewall add rule name="ISO27001Portal" dir=in action=allow protocol=TCP localport=5013
    echo Regla de firewall agregada
) else (
    echo Regla de firewall ya existe
)

echo.

REM ============================================================================
REM INSTALACION COMPLETADA
REM ============================================================================

echo.
echo ================================================================================
echo  INSTALACION COMPLETADA EXITOSAMENTE
echo ================================================================================
echo.
echo  El portal ISO 27001:2022 esta instalado y corriendo como servicio de Windows
echo.
echo  ACCESO:
echo    URL Local:    http://localhost:5013
echo    URL Red:      http://%COMPUTERNAME%:5013
echo.
echo  CREDENCIALES POR DEFECTO:
echo    Email:        admin@iso27001.com
echo    Password:     admin123
echo.
echo  SERVICIO:
echo    Nombre:       ISO27001Portal
echo    Estado:       Iniciado automaticamente
echo    Gestion:      services.msc (Servicios de Windows)
echo.
echo  COMANDOS UTILES:
echo    Ver estado:   nssm status ISO27001Portal
echo    Detener:      nssm stop ISO27001Portal
echo    Iniciar:      nssm start ISO27001Portal
echo    Reiniciar:    nssm restart ISO27001Portal
echo.
echo  LOGS:
echo    Salida:       %~dp0logs\service_output.log
echo    Errores:      %~dp0logs\service_error.log
echo.
echo  BANCO DE PREGUNTAS:
echo    Total:        2000+ preguntas profesionales
echo    Seleccion:    100 aleatorias por evaluacion
echo.
echo ================================================================================
echo.

REM Abrir navegador
echo Abriendo navegador en 5 segundos...
timeout /t 5 /nobreak
start http://localhost:5013

echo.
echo Presione cualquier tecla para salir...
pause >nul

exit /b 0
