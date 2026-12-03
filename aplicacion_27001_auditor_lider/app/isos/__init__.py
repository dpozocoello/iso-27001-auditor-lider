"""
Módulo ISOs - Portal Educativo sobre Normas ISO
"""
from flask import Blueprint, render_template

isos_bp = Blueprint('isos', __name__, url_prefix='/isos')

# Información de ISOs
ISOS_INFO = {
    '27001': {
        'nombre': 'ISO/IEC 27001:2022',
        'titulo': 'Requisitos del Sistema de Gestión de Seguridad de la Información',
        'certificable': True,
        'descripcion': 'Norma internacional que especifica los requisitos para establecer, implementar, mantener y mejorar continuamente un SGSI.',
        'objetivo': 'Proteger la confidencialidad, integridad y disponibilidad de la información mediante la gestión de riesgos.',
        'beneficios': [
            'Gestión sistemática de riesgos de seguridad',
            'Cumplimiento con requisitos legales y contractuales',
            'Ventaja competitiva y confianza del cliente',
            'Reducción de incidentes de seguridad',
            'Mejora continua de la seguridad'
        ],
        'requisitos': ['4. Contexto', '5. Liderazgo', '6. Planificación', '7. Apoyo', '8. Operación', '9. Evaluación', '10. Mejora'],
        'relaciones': ['ISO 27002 (controles)', 'ISO 27005 (riesgos)', 'ISO 19011 (auditoría)']
    },
    '27002': {
        'nombre': 'ISO/IEC 27002:2022',
        'titulo': 'Controles de Seguridad de la Información',
        'certificable': False,
        'descripcion': 'Código de buenas prácticas con 93 controles organizacionales, de personas, físicos y tecnológicos.',
        'objetivo': 'Proporcionar guía para seleccionar e implementar controles de seguridad',
        'beneficios': [
            'Catálogo completo de controles de seguridad',
            'Guía de implementación práctica',
            'Base para SOA de ISO 27001',
            'Mejores prácticas internacionales'
        ],
        'controles': ['A.5 Organizacionales (37)', 'A.6 Personas (8)', 'A.7 Físicos (14)', 'A.8 Tecnológicos (34)'],
        'relaciones': ['ISO 27001 (complementa)', 'ISO 27005 (apoya evaluación)']
    },
    '27005': {
        'nombre': 'ISO/IEC 27005:2022',
        'titulo': 'Gestión de Riesgos de Seguridad de la Información',
        'certificable': False,
        'descripcion': 'Directrices para la gestión de riesgos de seguridad de la información.',
        'objetivo': 'Proporcionar metodología para evaluación y tratamiento de riesgos',
        'proceso': ['Establecer contexto', 'Identificar riesgos', 'Analizar riesgos', 'Evaluar riesgos', 'Tratar riesgos', 'Monitorear'],
        'relaciones': ['ISO 27001 (metodología para 6.1)', 'ISO 31000 (gestión de riesgos)']
    }
}

@isos_bp.route('/')
def index():
    """Página principal del portal ISOs"""
    return render_template('isos/index.html', isos=ISOS_INFO, title='ISOs de Seguridad')

@isos_bp.route('/<codigo>')
def detalle(codigo):
    """Detalle de una ISO específica"""
    if codigo in ISOS_INFO:
        return render_template('isos/detalle.html', iso=ISOS_INFO[codigo], codigo=codigo, title=ISOS_INFO[codigo]['nombre'])
    return "ISO no encontrada", 404
