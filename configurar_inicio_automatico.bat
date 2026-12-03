@echo off
REM ============================================================================
REM Script alternativo: Crear tarea programada en Windows Task Scheduler
REM para inicio automático del portal ISO 27001
REM ============================================================================

echo.
echo ========================================================================
echo  CONFIGURACION DE INICIO AUTOMATICO - Portal ISO 27001:2022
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

echo [1/3] Configurando tarea programada...
echo.

REM Ruta del proyecto
set PROJECT_DIR=%~dp0
set PYTHON_EXE=python.exe
set SCRIPT_FILE=%PROJECT_DIR%run.py
set TASK_NAME=ISO27001Portal

echo Directorio: %PROJECT_DIR%
echo Script: %SCRIPT_FILE%
echo.

REM Eliminar tarea existente si existe
schtasks /Delete /TN "%TASK_NAME%" /F >nul 2>&1

echo [2/3] Creando tarea programada...
echo.

REM Crear tarea programada que se ejecuta al inicio
schtasks /Create /TN "%TASK_NAME%" ^
    /TR "\"%PYTHON_EXE%\" \"%SCRIPT_FILE%\"" ^
    /SC ONSTART ^
    /RU "%USERNAME%" ^
    /RL HIGHEST ^
    /F

if %errorLevel% equ 0 (
    echo Tarea creada exitosamente.
) else (
    echo ERROR: No se pudo crear la tarea programada.
    pause
    exit /b 1
)

echo.
echo [3/3] Iniciando portal...
echo.

REM Iniciar la tarea inmediatamente (para probar)
schtasks /Run /TN "%TASK_NAME%"

timeout /t 3 /nobreak >nul

echo.
echo ========================================================================
echo  CONFIGURACION COMPLETADA
echo ========================================================================
echo.
echo El portal se iniciara automaticamente al arrancar Windows.
echo.
echo El portal estara disponible en: http://localhost:5013
echo.
echo Para verificar la tarea:
echo   1. Abre "Programador de tareas" (taskschd.msc)
echo   2. Busca "ISO27001Portal"
echo.
echo Para deshabilitar el inicio automatico:
echo   schtasks /Delete /TN "ISO27001Portal" /F
echo.
pause
