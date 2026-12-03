#!/bin/bash
################################################################################
# INSTALADOR COMPLETO ISO 27001:2022 - UBUNTU 24.04
# Instala todo automáticamente: PostgreSQL, Python, dependencias, 2000 preguntas
################################################################################

set -e  # Salir si hay error

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Funciones de utilidad
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

log_error() {
    echo -e "${RED}[✗]${NC} $1"
}

# Banner
echo ""
echo "================================================================================"
echo " INSTALADOR COMPLETO - SISTEMA ISO 27001:2022 CERTIFICATION"
echo " Para Ubuntu 24.04 LTS - 64 bits"
echo "================================================================================"
echo ""

# Verificar que es Ubuntu 24.04
if [ ! -f /etc/lsb-release ]; then
    log_error "Este script es solo para Ubuntu"
    exit 1
fi

source /etc/lsb-release
if [ "$DISTRIB_RELEASE" != "24.04" ]; then
    log_warning "Este script está diseñado para Ubuntu 24.04, detectado: $DISTRIB_RELEASE"
    read -p "¿Continuar de todos modos? (s/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Ss]$ ]]; then
        exit 1
    fi
fi

# Verificar privilegios sudo
if [ "$EUID" -eq 0 ]; then
    log_warning "No ejecutar como root directamente, usar sudo"
    exit 1
fi

if ! sudo -v; then
    log_error "Se requieren privilegios sudo"
    exit 1
fi

INSTALL_DIR=$(pwd)

################################################################################
# PASO 1: ACTUALIZAR SISTEMA
################################################################################

log_info "[1/10] Actualizando sistema..."
echo ""

sudo apt-get update
sudo apt-get upgrade -y

log_success "Sistema actualizado"
echo ""

################################################################################
# PASO 2: INSTALAR POSTGRESQL
################################################################################

log_info "[2/10] Instalando PostgreSQL 17..."
echo ""

if command -v psql &> /dev/null; then
    log_success "PostgreSQL ya está instalado"
    psql --version
else
    # Agregar repositorio oficial de PostgreSQL
    sudo apt-get install -y postgresql-common
    sudo /usr/share/postgresql-common/pgdg/apt.postgresql.org.sh -y
    
    # Instalar PostgreSQL 17
    sudo apt-get install -y postgresql-17 postgresql-contrib-17
    
    # Iniciar y habilitar servicio
    sudo systemctl start postgresql
    sudo systemctl enable postgresql
    
    log_success "PostgreSQL instalado y configurado"
fi

echo ""

################################################################################
# PASO 3: CONFIGURAR POSTGRESQL
################################################################################

log_info "[3/10] Configurando PostgreSQL..."
echo ""

# Configurar password para usuario postgres
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'postgres';"

# Crear base de datos si no existe
DB_EXISTS=$(sudo -u postgres psql -lqt | cut -d \| -f 1 | grep -w iso27001_certification | wc -l)
if [ $DB_EXISTS -eq 0 ]; then
    sudo -u postgres createdb iso27001_certification
    log_success "Base de datos creada"
else
    log_success "Base de datos ya existe"
fi

# Configurar autenticación
PG_HBA="/etc/postgresql/17/main/pg_hba.conf"
if [ -f "$PG_HBA" ]; then
    sudo sed -i 's/peer/md5/g' "$PG_HBA"
    sudo sed -i 's/ident/md5/g' "$PG_HBA"
    sudo systemctl restart postgresql
    log_success "Autenticación configurada"
fi

echo ""

################################################################################
# PASO 4: INSTALAR PYTHON 3.12
################################################################################

log_info "[4/10] Instalando Python 3.12..."
echo ""

if command -v python3.12 &> /dev/null; then
    log_success "Python 3.12 ya está instalado"
    python3.12 --version
else
    sudo apt-get install -y python3.12 python3.12-venv python3.12-dev
    log_success "Python 3.12 instalado"
fi

# Instalar pip
sudo apt-get install -y python3-pip

echo ""

################################################################################
# PASO 5: CREAR ENTORNO VIRTUAL
################################################################################

log_info "[5/10] Creando entorno virtual..."
echo ""

if [ ! -d "venv" ]; then
    python3.12 -m venv venv
    log_success "Entorno virtual creado"
else
    log_success "Entorno virtual ya existe"
fi

# Activar entorno virtual
source venv/bin/activate

# Actualizar pip
pip install --upgrade pip

echo ""

################################################################################
# PASO 6: INSTALAR DEPENDENCIAS PYTHON
################################################################################

log_info "[6/10] Instalando dependencias Python..."
echo ""

# Instalar dependencias del sistema para psycopg2
sudo apt-get install -y libpq-dev python3-dev build-essential

if [ -f "requirements_web.txt" ]; then
    pip install -r requirements_web.txt
    log_success "Dependencias instaladas"
else
    log_error "No se encuentra requirements_web.txt"
    exit 1
fi

echo ""

################################################################################
# PASO 7: INICIALIZAR BASE DE DATOS
################################################################################

log_info "[7/10] Inicializando estructura de base de datos..."
echo ""

if [ -f "inicializar_web.py" ]; then
    python inicializar_web.py
    log_success "Base de datos inicializada"
else
    log_error "No se encuentra inicializar_web.py"
    exit 1
fi

echo ""

################################################################################
# PASO 8: CARGAR 2000+ PREGUNTAS
################################################################################

log_info "[8/10] Cargando 2000+ preguntas profesionales..."
echo ""

if [ -f "agregar_hasta_2000.py" ]; then
    python agregar_hasta_2000.py
    log_success "Preguntas cargadas"
elif [ -f "cargar_preguntas.py" ]; then
    log_warning "Usando cargador de preguntas base"
    python cargar_preguntas.py
else
    log_error "No se encuentran scripts de carga de preguntas"
    exit 1
fi

echo ""

################################################################################
# PASO 9: CREAR SERVICIO SYSTEMD
################################################################################

log_info "[9/10] Configurando servicio systemd..."
echo ""

# Crear archivo de servicio
SERVICE_FILE="/etc/systemd/system/iso27001-portal.service"

sudo tee $SERVICE_FILE > /dev/null <<EOF
[Unit]
Description=Portal ISO 27001:2022 Certification
After=network.target postgresql.service
Wants=postgresql.service

[Service]
Type=simple
User=$USER
WorkingDirectory=$INSTALL_DIR
Environment="PATH=$INSTALL_DIR/venv/bin:/usr/bin"
Environment="FLASK_ENV=production"
ExecStart=$INSTALL_DIR/venv/bin/python $INSTALL_DIR/run_production.py
Restart=always
RestartSec=10
StandardOutput=append:$INSTALL_DIR/logs/service_output.log
StandardError=append:$INSTALL_DIR/logs/service_error.log

[Install]
WantedBy=multi-user.target
EOF

log_success "Archivo de servicio creado"

# Crear directorio de logs
mkdir -p logs

# Recargar systemd
sudo systemctl daemon-reload

# Habilitar e iniciar servicio
sudo systemctl enable iso27001-portal
sudo systemctl start iso27001-portal

log_success "Servicio configurado e iniciado"

echo ""

################################################################################
# PASO 10: CONFIGURAR FIREWALL
################################################################################

log_info "[10/10] Configurando firewall..."
echo ""

if command -v ufw &> /dev/null; then
    # Permitir puerto 5000
    sudo ufw allow 5000/tcp comment 'ISO27001 Portal'
    
    # Activar firewall si no está activo
    sudo ufw --force enable
    
    log_success "Firewall configurado"
else
    log_warning "UFW no está instalado, salteando configuración de firewall"
fi

echo ""

################################################################################
# INSTALACIÓN COMPLETADA
################################################################################

# Obtener IP del servidor
SERVER_IP=$(hostname -I | awk '{print $1}')

echo ""
echo "================================================================================"
echo " INSTALACIÓN COMPLETADA EXITOSAMENTE"
echo "================================================================================"
echo ""
echo " El portal ISO 27001:2022 está instalado y corriendo como servicio de sistema"
echo ""
echo " ACCESO:"
echo "   URL Local:     http://localhost:5000"
echo "   URL Red:       http://${SERVER_IP}:5000"
echo ""
echo " CREDENCIALES POR DEFECTO:"
echo "   Email:         admin@iso27001.com"
echo "   Password:      admin123"
echo ""
echo " SERVICIO:"
echo "   Nombre:        iso27001-portal"
echo "   Estado:        Activo"
echo "   Inicio:        Automático con el sistema"
echo ""
echo " COMANDOS ÚTILES:"
echo "   Ver estado:    sudo systemctl status iso27001-portal"
echo "   Detener:       sudo systemctl stop iso27001-portal"
echo "   Iniciar:       sudo systemctl start iso27001-portal"
echo "   Reiniciar:     sudo systemctl restart iso27001-portal"
echo "   Ver logs:      sudo journalctl -u iso27001-portal -f"
echo ""
echo " LOGS:"
echo "   Salida:        $INSTALL_DIR/logs/service_output.log"
echo "   Errores:       $INSTALL_DIR/logs/service_error.log"
echo ""
echo " BANCO DE PREGUNTAS:"
echo "   Total:         2000+ preguntas profesionales"
echo "   Selección:     100 aleatorias por evaluación"
echo ""
echo " ENTORNO VIRTUAL:"
echo "   Activar:       source $INSTALL_DIR/venv/bin/activate"
echo ""
echo "================================================================================"
echo ""

# Mostrar estado del servicio
log_info "Estado del servicio:"
sudo systemctl status iso27001-portal --no-pager

echo ""
log_success "¡Instalación completada! El portal está disponible en http://localhost:5000"
echo ""

exit 0
