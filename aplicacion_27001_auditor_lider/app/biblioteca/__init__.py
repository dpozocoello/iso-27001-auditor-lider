"""
Módulo Biblioteca - Gestión de Documentos
"""
from flask import Blueprint, render_template, send_file, request, jsonify
from flask_login import login_required
import os

biblioteca_bp = Blueprint('biblioteca', __name__, url_prefix='/biblioteca')

@biblioteca_bp.route('/')
@login_required
def index():
    """Página principal de la biblioteca"""
    documentos = {
        'normas': [
            {'titulo': 'ISO 27001:2022 (Español)', 'archivo': 'ISO_27001_2022_ES.pdf', 'tamano': '1.2 MB'},
            {'titulo': 'ISO 27002:2022', 'archivo': 'ISO_27002_2022.pdf', 'tamano': '2.1 MB'},
            {'titulo': 'ISO 27005:2022', 'archivo': 'ISO_27005_2022.pdf', 'tamano': '1.5 MB'},
        ],
        'guias': [
            {'titulo': 'Guía de Estudio Completa', 'archivo': 'Guia_Estudio_ISO27001_2022.md', 'tamano': '44 KB'},
            {'titulo': 'Casos de Estudio', 'archivo': 'Casos_Estudio_ISO27001.md', 'tamano': '23 KB'},
            {'titulo': 'Banco de Preguntas', 'archivo': 'Banco_Preguntas_ISO27001.md', 'tamano': '52 KB'},
        ],
        'material': [
            {'titulo': 'Checklist de Auditoría', 'archivo': 'checklist_auditoria.pdf', 'tamano': '200 KB'},
            {'titulo': 'Template SOA', 'archivo': 'template_soa.xlsx', 'tamano': '35 KB'},
        ]
    }
    
    return render_template('biblioteca/index.html', documentos=documentos, title='Biblioteca')

@biblioteca_bp.route('/descargar/<categoria>/<archivo>')
@login_required
def descargar(categoria, archivo):
    """Descargar documento"""
    ruta = os.path.join('documentos', categoria, archivo)
    if os.path.exists(ruta):
        return send_file(ruta, as_attachment=True)
    return "Archivo no encontrado", 404
