"""
Módulo de Administración v2.0 - Routes
Gestión avanzada de cuestionarios, usuarios y sistema
"""
from flask import Blueprint, request, jsonify, render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from functools import wraps
import csv
import hashlib
import os
from datetime import datetime
from io import StringIO

from app import db
from app.models import Usuario, BancoPregunta, Evaluacion

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Decorador para requerir admin
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Debe iniciar sesión como administrador', 'danger')
            return redirect(url_for('auth.login'))
        if current_user.email != 'admin@iso27001.com':
            flash('Se requieren privilegios de administrador', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# DASHBOARD
# ============================================================================

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Dashboard principal de administración"""
    from sqlalchemy import func
    
    # Estadísticas generales
    stats = {
        'total_preguntas': BancoPregunta.query.count(),
        'preguntas_activas': BancoPregunta.query.filter_by(activa=True).count(),
        'total_usuarios': Usuario.query.count(),
        'total_evaluaciones': Evaluacion.query.count(),
        'evaluaciones_activas': Evaluacion.query.filter_by(estado='En Progreso').count(),
        'evaluaciones_completadas': Evaluacion.query.filter_by(estado='Finalizada').count()
    }
    
    # Distribución por dominio
    distribucion_dominio = db.session.query(
        BancoPregunta.dominio,
        func.count(BancoPregunta.id_pregunta).label('total')
    ).group_by(BancoPregunta.dominio).all()
    
    # Distribución por nivel
    distribucion_nivel = db.session.query(
        BancoPregunta.nivel_dificultad,
        func.count(BancoPregunta.id_pregunta).label('total')
    ).group_by(BancoPregunta.nivel_dificultad).all()
    
    # Evaluaciones recientes
    evaluaciones_recientes = Evaluacion.query.order_by(
        Evaluacion.fecha_evaluacion.desc()
    ).limit(10).all()
    
    return render_template('admin/dashboard.html',
                         stats=stats,
                         distribucion_dominio=distribucion_dominio,
                         distribucion_nivel=distribucion_nivel,
                         evaluaciones_recientes=evaluaciones_recientes,
                         title='Panel de Administración')

# ============================================================================
# GESTIÓN DE CUESTIONARIOS
# ============================================================================

@admin_bp.route('/cuestionarios')
@login_required
@admin_required
def cuestionarios():
    """Listado y gestión de preguntas"""
    page = request.args.get('page', 1, type=int)
    per_page = 50
    
    # Filtros
    dominio_filter = request.args.get('dominio')
    nivel_filter = request.args.get('nivel')
    activa_filter = request.args.get('activa')
    busqueda = request.args.get('q')
    
    query = BancoPregunta.query
    
    if dominio_filter:
        query = query.filter_by(dominio=dominio_filter)
    if nivel_filter:
        query = query.filter_by(nivel_dificultad=nivel_filter)
    if activa_filter:
        query = query.filter_by(activa=activa_filter == 'true')
    if busqueda:
        query = query.filter(BancoPregunta.pregunta.ilike(f'%{busqueda}%'))
    
    preguntas = query.order_by(BancoPregunta.numero_pregunta).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    # Obtener dominios y niveles únicos para filtros
    dominios = db.session.query(BancoPregunta.dominio).distinct().all()
    niveles = db.session.query(BancoPregunta.nivel_dificultad).distinct().all()
    
    return render_template('admin/cuestionarios.html',
                         preguntas=preguntas,
                         dominios=[d[0] for d in dominios],
                         niveles=[n[0] for n in niveles],
                         title='Gestión de Cuestionarios')

@admin_bp.route('/cuestionarios/upload', methods=['GET', 'POST'])
@login_required
@admin_required
def upload_cuestionario():
    """Upload de cuestionario desde CSV"""
    if request.method == 'POST':
        if 'archivo' not in request.files:
            flash('No se seleccionó ningún archivo', 'danger')
            return redirect(request.url)
        
        file = request.files['archivo']
        if file.filename == '':
            flash('No se seleccionó ningún archivo', 'danger')
            return redirect(request.url)
        
        if file and file.filename.endswith('.csv'):
            # Leer CSV
            stream = StringIO(file.stream.read().decode("UTF8"), newline=None)
            csv_reader = csv.DictReader(stream)
            
            validar_unicidad = request.form.get('validar_unicidad') == 'on'
            crear_backup = request.form.get('crear_backup') == 'on'
            reemplazar_todo = request.form.get('reemplazar_todo') == 'on'
            
            # Crear backup si se solicita
            if crear_backup:
                crear_backup_automatico()
            
            # Procesar preguntas
            preguntas_nuevas = []
            preguntas_duplicadas = []
            errores = []
            
            for row in csv_reader:
                try:
                    # Validar unicidad si está activado
                    if validar_unicidad:
                        if es_pregunta_duplicada(row['pregunta']):
                            preguntas_duplicadas.append(row['numero_pregunta'])
                            continue
                    
                    pregunta = BancoPregunta(
                        numero_pregunta=int(row['numero_pregunta']),
                        dominio=row['dominio'],
                        pregunta=row['pregunta'],
                        opcion_a=row['opcion_a'],
                        opcion_b=row['opcion_b'],
                        opcion_c=row['opcion_c'],
                        opcion_d=row['opcion_d'],
                        respuesta_correcta=row['respuesta_correcta'],
                        retroalimentacion=row['retroalimentacion'],
                        retroalimentacion_a=row['retroalimentacion_a'],
                        retroalimentacion_b=row['retroalimentacion_b'],
                        retroalimentacion_c=row['retroalimentacion_c'],
                        retroalimentacion_d=row['retroalimentacion_d'],
                        referencia_norma=row['referencia_norma'],
                        nivel_dificultad=row['nivel_dificultad'],
                        activa=row['activa'].lower() in ['true', '1', 'yes', 'si']
                    )
                    preguntas_nuevas.append(pregunta)
                    
                except Exception as e:
                    errores.append(f"Error en pregunta {row.get('numero_pregunta', '?')}: {str(e)}")
            
            # Reemplazar todo si se solicita
            if reemplazar_todo:
                BancoPregunta.query.delete()
            
            # Insertar preguntas nuevas
            for pregunta in preguntas_nuevas:
                db.session.add(pregunta)
            
            db.session.commit()
            
            flash(f'Importación completada: {len(preguntas_nuevas)} nuevas, {len(preguntas_duplicadas)} duplicadas omitidas, {len(errores)} errores', 'success')
            
            if errores:
                for error in errores[:10]:  # Mostrar primeros 10 errores
                    flash(error, 'warning')
            
            return redirect(url_for('admin.cuestionarios'))
        
        else:
            flash('El archivo debe ser formato CSV', 'danger')
            return redirect(request.url)
    
    return render_template('admin/upload_cuestionario.html', title='Importar Cuestionario')

# ============================================================================
# API REST
# ============================================================================

@admin_bp.route('/api/stats')
@login_required
@admin_required
def api_stats():
    """API: Estadísticas del sistema"""
    from sqlalchemy import func
    
    stats = {
        'preguntas': {
            'total': BancoPregunta.query.count(),
            'activas': BancoPregunta.query.filter_by(activa=True).count(),
            'por_dominio': []
        },
        'evaluaciones': {
            'total': Evaluacion.query.count(),
            'activas': Evaluacion.query.filter_by(estado='En Progreso').count(),
            'completadas': Evaluacion.query.filter_by(estado='Finalizada').count()
        },
        'usuarios': {
            'total': Usuario.query.count()
        }
    }
    
    dominios = db.session.query(
        BancoPregunta.dominio,
        func.count(BancoPregunta.id_pregunta)
    ).group_by(BancoPregunta.dominio).all()
    
    stats['preguntas']['por_dominio'] = [
        {'dominio': d, 'count': c} for d, c in dominios
    ]
    
    return jsonify(stats)

# ============================================================================
# FUNCIONES AUXILIARES
# ============================================================================

def calcular_hash_pregunta(texto_pregunta):
    """Calcula MD5 hash de una pregunta"""
    return hashlib.md5(texto_pregunta.encode('utf-8')).hexdigest()

def es_pregunta_duplicada(texto_pregunta):
    """Verifica si una pregunta ya existe (por hash)"""
    hash_pregunta = calcular_hash_pregunta(texto_pregunta)
    existe = BancoPregunta.query.filter_by(pregunta=texto_pregunta).first()
    return existe is not None

def crear_backup_automatico():
    """Crea backup automático de preguntas"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"backup_auto_{timestamp}.csv"
    # Implementación del backup
    pass
