"""
Blueprint de Administración
API para gestión de preguntas y timer
"""
from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from functools import wraps
from app.models import Usuario, BancoPregunta, Evaluacion, SesionEvaluacion
from app import db
from datetime import datetime

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Decorador para requer admin
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({"error": "No autenticado"}), 401
        if current_user.email != 'admin@iso27001.com':  # Usuario admin específico
            return jsonify({"error": "Se requieren privilegios de administrador"}), 403
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Dashboard de administración"""
    stats = {
        'total_preguntas': BancoPregunta.query.count(),
        'preguntas_activas': BancoPregunta.query.filter_by(activa=True).count(),
        'total_usuarios': Usuario.query.count(),
        'total_evaluaciones': Evaluacion.query.count(),
        'evaluaciones_activas': Evaluacion.query.filter_by(estado='En Progreso').count()
    }
    
    # Distribución por dominio
    from sqlalchemy import func
    distribucion = db.session.query(
        BancoPregunta.dominio, 
        func.count(BancoPregunta.id_pregunta)
    ).group_by(BancoPregunta.dominio).all()
    
    return render_template('admin/dashboard.html', 
                         stats=stats,
                         distribucion=distribucion,
                         title='Panel de Administración')

@admin_bp.route('/api/preguntas/estadisticas')
@login_required
@admin_required
def estadisticas_preguntas():
    """API: Estadísticas del banco de preguntas"""
    from sqlalchemy import func
    
    total = BancoPregunta.query.count()
    activas = BancoPregunta.query.filter_by(activa=True).count()
    
    por_dominio = db.session.query(
        BancoPregunta.dominio,
        func.count(BancoPregunta.id_pregunta).label('total')
    ).group_by(BancoPregunta.dominio).all()
    
    por_nivel = db.session.query(
        BancoPregunta.nivel_dificultad,
        func.count(BancoPregunta.id_pregunta).label('total')
    ).group_by(BancoPregunta.nivel_dificultad).all()
    
    return jsonify({
        "total_preguntas": total,
        "preguntas_activas": activas,
        "preguntas_inactivas": total - activas,
        "por_dominio": [{"dominio": d, "count": c} for d, c in por_dominio],
        "por_nivel": [{"nivel": n, "count": c} for n, c in por_nivel]
    })

@admin_bp.route('/api/preguntas/restaurar', methods=['POST'])
@login_required
@admin_required
def restaurar_preguntas():
    """
    API: Restaurar todas las preguntas a estado activo
    Requiere confirmación con password
    """
    data = request.get_json()
    password = data.get('password')
    
    # Verificar password del admin
    if not current_user.check_password(password):
        return jsonify({"error": "Password incorrecto"}), 403
    
    try:
        # Activar todas las preguntas
        updated = BancoPregunta.query.update({"activa": True})
        db.session.commit()
        
        return jsonify({
            "success": True,
            "mensaje": f"{updated} preguntas restauradas a estado activo",
            "total_activas": BancoPregunta.query.filter_by(activa=True).count()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/api/evaluacion/<int:id>/timer/reiniciar', methods=['POST'])
@login_required
@admin_required
def reiniciar_timer(id):
    """
    API: Reiniciar timer de una evaluación específica
    Requiere password de administrador
    """
    data = request.get_json()
    password = data.get('password')
    minutos_adicionales = data.get('minutos', 120)  # Por defecto 120 minutos
    
    # Verificar password
    if not current_user.check_password(password):
        return jsonify({"error": "Password incorrecto"}), 403
    
    # Buscar evaluación
    evaluacion = Evaluacion.query.get_or_404(id)
    
    if not evaluacion.sesion:
        return jsonify({"error": "Evaluación no tiene sesión activa"}), 400
    
    try:
        # Reiniciar timer
        sesion = evaluacion.sesion
        sesion.tiempo_restante_segundos = minutos_adicionales * 60
        sesion.inicio_timer = datetime.utcnow()
        sesion.esta_activa = True
        
        db.session.commit()
        
        return jsonify({
            "success": True,
            "mensaje": f"Timer reiniciado a {minutos_adicionales} minutos",
            "id_evaluacion": id,
            "tiempo_restante_segundos": sesion.tiempo_restante_segundos,
            "nueva_hora_inicio": sesion.inicio_timer.isoformat()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/api/evaluacion/<int:id>/timer/agregar', methods=['POST'])
@login_required
@admin_required
def agregar_tiempo(id):
    """
    API: Agregar tiempo adicional a evaluación en progreso
    """
    data = request.get_json()
    password = data.get('password')
    minutos_adicionales = data.get('minutos', 30)
    
    if not current_user.check_password(password):
        return jsonify({"error": "Password incorrecto"}), 403
    
    evaluacion = Evaluacion.query.get_or_404(id)
    
    if evaluacion.esta_finalizada:
        return jsonify({"error": "Evaluación ya finalizada"}), 400
    
    if not evaluacion.sesion or not evaluacion.sesion.esta_activa:
        return jsonify({"error": "Sesión no activa"}), 400
    
    try:
        sesion = evaluacion.sesion
        sesion.tiempo_restante_segundos += (minutos_adicionales * 60)
        db.session.commit()
        
        return jsonify({
            "success": True,
            "mensaje": f"{minutos_adicionales} minutos agregados",
            "id_evaluacion": id,
            "tiempo_restante_segundos": sesion.tiempo_restante_segundos
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@admin_bp.route('/api/evaluaciones/activas')
@login_required
@admin_required
def evaluaciones_activas():
    """API: Lista de evaluaciones en progreso"""
    evaluaciones = Evaluacion.query.filter_by(estado='En Progreso').all()
    
    result = []
    for ev in evaluaciones:
        if ev.sesion:
            result.append({
                "id_evaluacion": ev.id_evaluacion,
                "id_usuario": ev.id_usuario,
                "usuario": ev.usuario.nombre_completo if ev.usuario else "N/A",
                "email": ev.usuario.email if ev.usuario else "N/A",
                "fecha_inicio": ev.fecha_evaluacion.isoformat(),
                "tiempo_restante_segundos": ev.sesion.tiempo_restante_actual,
                "esta_activa": ev.sesion.esta_activa
            })
    
    return jsonify({
        "total": len(result),
        "evaluaciones": result
    })

@admin_bp.route('/api/preguntas/limpiar', methods=['POST'])
@login_required
@admin_required
def limpiar_preguntas():
    """
    API: PELIGROSO - Eliminar TODAS las preguntas
    Requiere confirmación explícita
    """
    data = request.get_json()
    password = data.get('password')
    confirmacion = data.get('confirmacion')  # Debe ser "ELIMINAR TODO"
    
    if not current_user.check_password(password):
        return jsonify({"error": "Password incorrecto"}), 403
    
    if confirmacion != "ELIMINAR TODO":
        return jsonify({"error": "Confirmación incorrecta. Debe ser 'ELIMINAR TODO'"}), 400
    
    try:
        # Primero eliminar detalles de evaluación
        from app.models import DetalleEvaluacion
        detalles_eliminados = DetalleEvaluacion.query.delete()
        
        # Luego eliminar preguntas
        preguntas_eliminadas = BancoPregunta.query.delete()
        
        db.session.commit()
        
        return jsonify({
            "success": True,
            "mensaje": "Banco de preguntas limpiado",
            "preguntas_eliminadas": preguntas_eliminadas,
            "detalles_eliminados": detalles_eliminados
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
