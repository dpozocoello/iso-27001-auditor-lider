from flask import render_template, abort, request, jsonify, send_file
from app.capacitacion import capacitacion_bp
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
import sys
import datetime
from app import db
from app.models import NotaCapacitacion
from .data_resumenes import resumenes_dias
from .data_foundation import FOUNDATION_META, FOUNDATION_MODULOS, FOUNDATION_TALLERES
from .data_foundation_anexos import FOUNDATION_ANEXO_A, FOUNDATION_GLOSARIO
from .data_foundation_slides import FOUNDATION_SLIDE_DECKS
from .foundation_slides_builder import (
    ensure_all_graphics,
    ensure_didactic_graphic,
    build_module_pptx,
    build_module_pdf,
    build_all_packages_zip,
)
from .data_lead_auditor_slides import LEAD_AUDITOR_SLIDES_META, LEAD_AUDITOR_SLIDE_DECKS
from .lead_auditor_slides_builder import (
    ensure_all_la_graphics,
    ensure_la_didactic_graphic,
    build_la_module_pptx,
    build_la_module_pdf,
    build_la_all_packages_zip,
)

if getattr(sys, 'frozen', False):
    HTML_DIR = os.path.join(sys._MEIPASS, 'app', 'static', 'capacitacion')
else:
    HTML_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'static', 'capacitacion')

@capacitacion_bp.route('/')
@login_required
def index():
    """Índice principal del módulo de estudio Auditor Líder con 5 módulos y paquetes de diapositivas."""
    ensure_all_la_graphics()
    paquetes_la = [
        {**deck, 'modulo_id': mod_id}
        for mod_id, deck in LEAD_AUDITOR_SLIDE_DECKS.items()
    ]
    return render_template(
        'capacitacion/index.html',
        title="Módulo de Capacitación Auditor Líder",
        resumenes=resumenes_dias,
        la_meta=LEAD_AUDITOR_SLIDES_META,
        paquetes_la=paquetes_la,
    )

@capacitacion_bp.route('/auditor-lider/presentacion/<modulo_id>')
@login_required
def la_presentacion(modulo_id):
    """Visor interactivo de diapositivas con Guía del Capacitador para ISO 27001 Auditor Líder."""
    deck = LEAD_AUDITOR_SLIDE_DECKS.get(modulo_id)
    if not deck:
        abort(404)
    ensure_la_didactic_graphic(deck['grafica_key'])
    mod_ids = list(LEAD_AUDITOR_SLIDE_DECKS.keys())
    idx = mod_ids.index(modulo_id)
    prev_id = mod_ids[idx - 1] if idx > 0 else None
    next_id = mod_ids[idx + 1] if idx < len(mod_ids) - 1 else None
    return render_template(
        'capacitacion/la_presentacion.html',
        title=f"Diapositivas Auditor Líder {deck['paquete_num']} — {deck['titulo']}",
        meta=LEAD_AUDITOR_SLIDES_META,
        modulo_id=modulo_id,
        deck=deck,
        prev_id=prev_id,
        next_id=next_id,
    )

@capacitacion_bp.route('/auditor-lider/diapositivas/<modulo_id>/descargar/<formato>')
@login_required
def descargar_la_diapositivas(modulo_id, formato):
    """Descarga un paquete de diapositivas de Auditor Líder en PPTX o PDF (con o sin Guía)."""
    deck = LEAD_AUDITOR_SLIDE_DECKS.get(modulo_id)
    if not deck or formato not in ('pptx', 'pdf'):
        abort(404)
    if formato == 'pptx':
        buf = build_la_module_pptx(modulo_id)
        return send_file(
            buf,
            as_attachment=True,
            download_name=f"{deck['archivo_base']}.pptx",
            mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation',
        )
    incluir_guia = request.args.get('guia', '1') != '0'
    buf = build_la_module_pdf(modulo_id, incluir_guia=incluir_guia)
    sufijo = "_con_Guia_Capacitador" if incluir_guia else "_Solo_Diapositivas"
    return send_file(
        buf,
        as_attachment=True,
        download_name=f"{deck['archivo_base']}{sufijo}.pdf",
        mimetype='application/pdf',
    )

@capacitacion_bp.route('/auditor-lider/diapositivas/descargar-todo/<formato>')
@login_required
def descargar_todas_la_diapositivas(formato):
    """Descarga un ZIP con los 5 paquetes de diapositivas Auditor Líder en PPTX o PDF."""
    if formato not in ('pptx', 'pdf'):
        abort(404)
    incluir_guia = request.args.get('guia', '1') != '0'
    buf = build_la_all_packages_zip(formato=formato, incluir_guia=incluir_guia)
    if formato == 'pptx':
        fname = "ISO27001_AuditorLider_5_Paquetes_Diapositivas_PPTX.zip"
    else:
        fname = (
            "ISO27001_AuditorLider_5_Paquetes_Diapositivas_PDF_con_Guia.zip"
            if incluir_guia
            else "ISO27001_AuditorLider_5_Paquetes_Diapositivas_PDF.zip"
        )
    return send_file(buf, as_attachment=True, download_name=fname, mimetype='application/zip')

@capacitacion_bp.route('/foundation')
@login_required
def foundation():
    """Apartado completo de ISO/IEC 27001:2022 Foundation (I27001F™) basado en el Syllabus V072026."""
    ensure_all_graphics()
    controles_planos = []
    for tema in FOUNDATION_ANEXO_A:
        for ctrl in tema['controles']:
            controles_planos.append({
                'codigo': ctrl['codigo'],
                'nombre': ctrl['nombre'],
                'tema': tema['tema_id'],
            })
    categorias_glosario = sorted({t['categoria'] for t in FOUNDATION_GLOSARIO})
    paquetes_slides = [
        {**FOUNDATION_SLIDE_DECKS[m['id']], 'modulo_id': m['id'], 'color': m['color'], 'icono': m['icono']}
        for m in FOUNDATION_MODULOS if m['id'] in FOUNDATION_SLIDE_DECKS
    ]
    return render_template(
        'capacitacion/foundation.html',
        title="ISO 27001:2022 Foundation (I27001F™)",
        meta=FOUNDATION_META,
        modulos=FOUNDATION_MODULOS,
        anexo_a=FOUNDATION_ANEXO_A,
        controles_planos=controles_planos,
        talleres=FOUNDATION_TALLERES,
        glosario=FOUNDATION_GLOSARIO,
        categorias_glosario=categorias_glosario,
        paquetes_slides=paquetes_slides,
    )

@capacitacion_bp.route('/foundation/presentacion/<modulo_id>')
@login_required
def foundation_presentacion(modulo_id):
    """Visor interactivo de diapositivas con Guía del Capacitador para dictar el módulo."""
    deck = FOUNDATION_SLIDE_DECKS.get(modulo_id)
    if not deck:
        abort(404)
    ensure_didactic_graphic(deck['grafica_key'])
    mod_ids = [m['id'] for m in FOUNDATION_MODULOS if m['id'] in FOUNDATION_SLIDE_DECKS]
    idx = mod_ids.index(modulo_id)
    prev_id = mod_ids[idx - 1] if idx > 0 else None
    next_id = mod_ids[idx + 1] if idx < len(mod_ids) - 1 else None
    return render_template(
        'capacitacion/foundation_presentacion.html',
        title=f"Diapositivas {deck['paquete_num']} — {deck['titulo']}",
        meta=FOUNDATION_META,
        modulo_id=modulo_id,
        deck=deck,
        modulos=FOUNDATION_MODULOS,
        prev_id=prev_id,
        next_id=next_id,
    )

@capacitacion_bp.route('/foundation/diapositivas/<modulo_id>/descargar/<formato>')
@login_required
def descargar_diapositivas(modulo_id, formato):
    """Descarga el paquete de diapositivas de un módulo en PPTX o PDF (con Guía del Capacitador)."""
    deck = FOUNDATION_SLIDE_DECKS.get(modulo_id)
    if not deck or formato not in ('pptx', 'pdf'):
        abort(404)
    if formato == 'pptx':
        buf = build_module_pptx(modulo_id)
        return send_file(
            buf,
            as_attachment=True,
            download_name=f"{deck['archivo_base']}.pptx",
            mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation',
        )
    incluir_guia = request.args.get('guia', '1') != '0'
    buf = build_module_pdf(modulo_id, incluir_guia=incluir_guia)
    sufijo = "_con_Guia_Capacitador" if incluir_guia else "_Solo_Diapositivas"
    return send_file(
        buf,
        as_attachment=True,
        download_name=f"{deck['archivo_base']}{sufijo}.pdf",
        mimetype='application/pdf',
    )

@capacitacion_bp.route('/foundation/diapositivas/descargar-todo/<formato>')
@login_required
def descargar_todas_diapositivas(formato):
    """Descarga un ZIP con los 11 paquetes de diapositivas en formato PPTX o PDF."""
    if formato not in ('pptx', 'pdf'):
        abort(404)
    incluir_guia = request.args.get('guia', '1') != '0'
    buf = build_all_packages_zip(formato=formato, incluir_guia=incluir_guia)
    if formato == 'pptx':
        fname = "ISO27001F_11_Paquetes_Diapositivas_PPTX.zip"
    else:
        fname = "ISO27001F_11_Paquetes_Diapositivas_PDF_con_Guia.zip" if incluir_guia else "ISO27001F_11_Paquetes_Diapositivas_PDF.zip"
    return send_file(buf, as_attachment=True, download_name=fname, mimetype='application/zip')

@capacitacion_bp.route('/foundation/modulo/<modulo_id>')
@login_required
def foundation_modulo(modulo_id):
    """Vista detallada de un módulo del Syllabus ISO 27001 Foundation con apuntes persistentes."""
    idx = next((i for i, m in enumerate(FOUNDATION_MODULOS) if m['id'] == modulo_id), None)
    if idx is None:
        abort(404)
    modulo = FOUNDATION_MODULOS[idx]
    prev_modulo = FOUNDATION_MODULOS[idx - 1] if idx > 0 else None
    next_modulo = FOUNDATION_MODULOS[idx + 1] if idx < len(FOUNDATION_MODULOS) - 1 else None
    taller_rel = next((t for t in FOUNDATION_TALLERES if t['id'] == modulo.get('taller_id')), None)
    return render_template(
        'capacitacion/foundation_modulo.html',
        title=f"Foundation {modulo['numero']} - {modulo['titulo']}",
        meta=FOUNDATION_META,
        modulo=modulo,
        modulos=FOUNDATION_MODULOS,
        prev_modulo=prev_modulo,
        next_modulo=next_modulo,
        taller_rel=taller_rel,
        norma_id=f"foundation_{modulo['id']}",
    )

@capacitacion_bp.route('/leer/<norma>')
@login_required
def leer(norma):
    """Visor del contenido estático HTML (documentación procesada)."""
    # Sanitizar (Prevenir path traversal)
    if '..' in norma or '/' in norma or '\\' in norma:
        abort(400)
    
    file_path = os.path.join(HTML_DIR, f"{norma}.html")
    
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    else:
        # Fallback o 404
        content = f"<div class='alert alert-danger'>Documento {norma} no procesado o no encontrado en formato HTML.</div>"
        
    return render_template('capacitacion/lector.html', 
                          title=f"{norma}", 
                          norma_id=norma,
                          content=content)

@capacitacion_bp.route('/notas/<norma>', methods=['GET'])
@login_required
def obtener_nota(norma):
    """Devuelve la nota actual del usuario para el documento indicado."""
    nota = NotaCapacitacion.query.filter_by(
        id_usuario=current_user.id_usuario, 
        documento_referencia=norma
    ).first()
    
    if nota:
        return jsonify({'status': 'success', 'contenido': nota.contenido})
    return jsonify({'status': 'not_found', 'contenido': ''})

@capacitacion_bp.route('/notas/guardar', methods=['POST'])
@login_required
def guardar_nota():
    """Guarda o actualiza la nota del usuario para un documento."""
    data = request.get_json()
    norma = data.get('norma')
    contenido = data.get('contenido', '')
    
    if not norma:
        return jsonify({'status': 'error', 'message': 'Falta referencia al documento'}), 400
        
    nota = NotaCapacitacion.query.filter_by(
        id_usuario=current_user.id_usuario, 
        documento_referencia=norma
    ).first()
    
    if nota:
        nota.contenido = contenido
        nota.fecha_modificacion = datetime.datetime.utcnow()
    else:
        nota = NotaCapacitacion(
            id_usuario=current_user.id_usuario,
            documento_referencia=norma,
            contenido=contenido
        )
        db.session.add(nota)
        
    try:
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Nota guardada correctamente'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'status': 'error', 'message': str(e)}), 500
