:: Script de verificación rápida del sistema instalado
@echo off
echo.
echo =============================================================================
echo  REPORTE DEL SISTEMA ISO 27001:2022
echo =============================================================================
echo.

echo [SISTEMA OPERATIVO]
systeminfo | findstr /B /C:"OS Name" /C:"OS Version" /C:"System Type"
echo.

echo [POSTGRESQL]
where psql >nul 2>&1 && (
    echo Instalado: SI
    psql --version
) || (
    echo Instalado: NO
)
echo.

echo [PYTHON]
where python >nul 2>&1 && (
    echo Instalado: SI
    python --version
) || (
    echo Instalado: NO
)
echo.

echo [SERVICIO ISO27001]
nssm status ISO27001Portal 2>nul && (
    echo Estado: Corriendo
    nssm status ISO27001Portal
) || (
    echo Estado: No instalado o detenido
)
echo.

echo [BASE DE DATOS]
set PGPASSWORD=postgres
psql -U postgres -d iso27001_certification -c "SELECT COUNT(*) as total_preguntas FROM banco_preguntas;" 2>nul || (
    echo Error: No se puede conectar a la base de datos
)
echo.

echo [FIREWALL]
netsh advfirewall firewall show rule name="ISO27001Portal" >nul 2>&1 && (
    echo Regla configurada: SI
) || (
    echo Regla configurada: NO
)
echo.

echo [ACCESO WEB]
curl -s http://localhost:5013 >nul 2>&1 && (
    echo Portal accesible: SI
    echo URL: http://localhost:5013
) || (
    echo Portal accesible: NO
)
echo.

echo =============================================================================
pause
