#!/bin/bash
################################################################################
# Script de verificación rápida del sistema instalado - Ubuntu
################################################################################

echo ""
echo "============================================================================="
echo " REPORTE DEL SISTEMA ISO 27001:2022"
echo "============================================================================="
echo ""

echo "[SISTEMA OPERATIVO]"
lsb_release -d
uname -m
echo ""

echo "[POSTGRESQL]"
if command -v psql &> /dev/null; then
    echo "Instalado: SI"
    psql --version
    systemctl is-active postgresql &> /dev/null && echo "Servicio: Activo" || echo "Servicio: Inactivo"
else
    echo "Instalado: NO"
fi
echo ""

echo "[PYTHON]"
if command -v python3.12 &> /dev/null; then
    echo "Instalado: SI"
    python3.12 --version
else
    echo "Instalado: NO"
fi
echo ""

echo "[SERVICIO ISO27001]"
if systemctl is-active iso27001-portal &> /dev/null; then
    echo "Estado: Activo"
    systemctl status iso27001-portal --no-pager | head -5
else
    echo "Estado: Inactivo o no instalado"
fi
echo ""

echo "[BASE DE DATOS]"
PGPASSWORD=postgres psql -U postgres -d iso27001_certification -c "SELECT COUNT(*) as total_preguntas FROM banco_preguntas;" 2>/dev/null || {
    echo "Error: No se puede conectar a la base de datos"
}
echo ""

echo "[FIREWALL]"
if command -v ufw &> /dev/null; then
    sudo ufw status | grep "5000" || echo "Regla no configurada"
else
    echo "UFW no instalado"
fi
echo ""

echo "[ACCESO WEB]"
if curl -s http://localhost:5000 > /dev/null 2>&1; then
    echo "Portal accesible: SI"
    echo "URL: http://localhost:5000"
    echo "IP: $(hostname -I | awk '{print $1}')"
else
    echo "Portal accesible: NO"
fi
echo ""

echo "============================================================================="
