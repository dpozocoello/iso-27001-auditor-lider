"""
Rutas del módulo de evaluaciones - CORE del sistema
"""
from datetime import datetime
from flask import render_template, redirect, url_for, flash, request, jsonify, send_file
from flask_login import login_required, current_user
from sqlalchemy import func
from app.evaluacion import evaluacion_bp
from app.models import Evaluacion, BancoPregunta, DetalleEvaluacion, SesionEvaluacion
from app import db
from app.config import Config
import os
import random

@evaluacion_bp.route('/dashboard')
@login_required
def dashboard():
    """Dashboard principal del usuario"""
    # Obtener últimas 5 evaluaciones
    evaluaciones_recientes = Evaluacion.query.filter_by(
        id_usuario=current_user.id_usuario
    ).order_by(Evaluacion.fecha_evaluacion.desc()).limit(5).all()
    
    # Estadísticas
    total_evaluaciones = Evaluacion.query.filter_by(
        id_usuario=current_user.id_usuario
    ).count()
    
    mejor_puntaje = db.session.query(func.max(Evaluacion.porcentaje)).filter_by(
        id_usuario=current_user.id_usuario
    ).scalar() or 0
    
    promedio = db.session.query(func.avg(Evaluacion.porcentaje)).filter(
        Evaluacion.id_usuario == current_user.id_usuario,
        Evaluacion.estado.in_(['Aprobada', 'Reprobada'])
    ).scalar() or 0
    
    aprobadas = Evaluacion.query.filter_by(
        id_usuario=current_user.id_usuario,
        aprobado=True
    ).count()
    
    tasa_aprobacion = (aprobadas / total_evaluaciones * 100) if total_evaluaciones > 0 else 0
    
    stats = {
        'total': total_evaluaciones,
        'mejor_puntaje': float(mejor_puntaje) if mejor_puntaje else 0,
        'promedio': float(promedio) if promedio else 0,
        'tasa_aprobacion': tasa_aprobacion
    }
    
    return render_template('evaluacion/dashboard.html',
                         evaluaciones=evaluaciones_recientes,
                         stats=stats,
                         title='Dashboard')

@evaluacion_bp.route('/nueva', methods=['GET', 'POST'])
@login_required
def nueva_evaluacion():
    """Iniciar nueva evaluación (Lead Auditor o ISO 27001 Foundation)"""
    modalidad = (
        request.form.get('modalidad')
        if request.method == 'POST'
        else request.args.get('modalidad', 'lead_auditor')
    )
    if modalidad not in ('lead_auditor', 'foundation'):
        modalidad = 'lead_auditor'

    es_foundation = (modalidad == 'foundation')
    num_preguntas_obj = Config.FOUNDATION_PREGUNTAS_TOTALES if es_foundation else Config.PREGUNTAS_TOTALES
    tiempo_minutos = Config.FOUNDATION_TIEMPO_MINUTOS if es_foundation else Config.TIEMPO_EVALUACION_MINUTOS
    pct_aprobacion = Config.FOUNDATION_PORCENTAJE_APROBACION if es_foundation else Config.PORCENTAJE_APROBACION

    if request.method == 'POST':
        # Crear nueva evaluación
        evaluacion = Evaluacion(
            id_usuario=current_user.id_usuario,
            estado='En Progreso',
            preguntas_totales=num_preguntas_obj,
            observaciones='MODALIDAD:foundation' if es_foundation else 'MODALIDAD:lead_auditor'
        )
        db.session.add(evaluacion)
        db.session.flush()  # Para obtener el ID
        
        # Crear sesión de evaluación
        sesion = SesionEvaluacion(
            id_evaluacion=evaluacion.id_evaluacion,
            tiempo_restante_segundos=tiempo_minutos * 60,
            ip_address=request.remote_addr,
            user_agent=request.user_agent.string[:255] if request.user_agent else None
        )
        db.session.add(sesion)
        
        from sqlalchemy.sql.expression import func as sql_func
        
        if es_foundation:
            # Selección enfocada a ISO 27001:2022 Foundation (Cláusulas 4–10 y Anexo A, sin casos de Auditor Líder ni ISO 19011)
            filtros_exclusion = [
                ~BancoPregunta.pregunta.like('CASO%'),
                ~BancoPregunta.pregunta.ilike('%19011%'),
                ~BancoPregunta.pregunta.ilike('%auditor líder%'),
                ~BancoPregunta.pregunta.ilike('%auditor lider%'),
                ~BancoPregunta.pregunta.ilike('%reunión de apertura%'),
                ~BancoPregunta.pregunta.ilike('%reunión de cierre%'),
                ~BancoPregunta.pregunta.ilike('%equipo auditor%'),
                BancoPregunta.activa == True,
            ]
            # Priorizar preguntas de nivel Básico e Intermedio
            candidatas_base = BancoPregunta.query.filter(
                *filtros_exclusion,
                BancoPregunta.nivel_dificultad.in_(['Básico', 'Basico', 'Intermedio', 'Medio', 'Fácil'])
            ).order_by(sql_func.random()).limit(num_preguntas_obj).all()

            preguntas = list(candidatas_base)
            ids_usados = {p.id_pregunta for p in preguntas}

            # Completar si hicieran falta preguntas hasta alcanzar num_preguntas_obj
            if len(preguntas) < num_preguntas_obj:
                faltantes = num_preguntas_obj - len(preguntas)
                extras = BancoPregunta.query.filter(
                    ~BancoPregunta.pregunta.like('CASO%'),
                    BancoPregunta.activa == True,
                    ~BancoPregunta.id_pregunta.in_(ids_usados) if ids_usados else True
                ).order_by(sql_func.random()).limit(faltantes).all()
                preguntas.extend(extras)

            random.shuffle(preguntas)
        else:
            # Inicializar detalle para las 100 preguntas - SELECCIÓN DINÁMICA (2 Casos + 98 Normales)
            preguntas_casos = BancoPregunta.query.filter(
                BancoPregunta.pregunta.like('CASO%'),
                BancoPregunta.activa == True
            ).order_by(sql_func.random()).limit(2).all()
            
            num_casos = len(preguntas_casos)
            restantes = num_preguntas_obj - num_casos
            
            preguntas_normales = BancoPregunta.query.filter(
                ~BancoPregunta.pregunta.like('CASO%'),
                BancoPregunta.activa == True
            ).order_by(sql_func.random()).limit(restantes).all()
            
            preguntas = preguntas_casos + preguntas_normales
            random.shuffle(preguntas)

        if len(preguntas) < num_preguntas_obj:
            flash(f'Error: Solo hay {len(preguntas)} preguntas activas disponibles. Se requieren {num_preguntas_obj}.', 'danger')
            db.session.rollback()
            return redirect(url_for('evaluacion.dashboard'))
        
        # Crear registros de detalle (sin respuesta aún)
        for pregunta in preguntas:
            detalle = DetalleEvaluacion(
                id_evaluacion=evaluacion.id_evaluacion,
                id_pregunta=pregunta.id_pregunta
            )
            db.session.add(detalle)
        
        db.session.commit()
        
        nombre_mod = 'ISO 27001 Foundation (I27001F™)' if es_foundation else 'ISO 27001 Auditor Líder'
        flash(f'¡Evaluación {nombre_mod} iniciada! Tienes {tiempo_minutos} minutos para {num_preguntas_obj} preguntas. ¡Éxito!', 'success')
        return redirect(url_for('evaluacion.realizar', id=evaluacion.id_evaluacion))
    
    # GET - Mostrar instrucciones según modalidad
    banco_disponible = BancoPregunta.query.filter_by(activa=True).count()
    return render_template('evaluacion/nueva.html',
                         modalidad=modalidad,
                         es_foundation=es_foundation,
                         total_preguntas=num_preguntas_obj,
                         banco_disponible=banco_disponible,
                         tiempo_minutos=tiempo_minutos,
                         porcentaje_aprobacion=pct_aprobacion,
                         title='Nueva Evaluación Foundation' if es_foundation else 'Nueva Evaluación Auditor Líder')

@evaluacion_bp.route('/<int:id>')
@login_required
def realizar(id):
    """Pantalla principal de evaluación"""
    evaluacion = Evaluacion.query.get_or_404(id)
    
    # Verificar que pertenece al usuario
    if evaluacion.id_usuario != current_user.id_usuario:
        flash('No tienes permiso para acceder a esta evaluación', 'danger')
        return redirect(url_for('evaluacion.dashboard'))
    
    # Si ya está finalizada, redirigir a resultado
    if evaluacion.esta_finalizada:
        return redirect(url_for('evaluacion.resultado', id=id))
    
    # Obtener sesión
    sesion = evaluacion.sesion
    if not sesion or not sesion.esta_activa:
        flash('Sesión de evaluación no válida', 'danger')
        return redirect(url_for('evaluacion.dashboard'))
    
    # Verificar si el tiempo se acabó
    if sesion.tiempo_restante_actual <= 0:
        flash('El tiempo se ha agotado. Finalizando evaluación...', 'warning')
        return redirect(url_for('evaluacion.finalizar', id=id))
    
    # Obtener preguntas con respuestas
    preguntas_data = db.session.query(
        BancoPregunta, DetalleEvaluacion
    ).join(
        DetalleEvaluacion, BancoPregunta.id_pregunta == DetalleEvaluacion.id_pregunta
    ).filter(
        DetalleEvaluacion.id_evaluacion == id
    ).order_by(
        BancoPregunta.numero_pregunta
    ).all()
    
    # Formatear datos
    preguntas = []
    for pregunta_obj, detalle_obj in preguntas_data:
        preguntas.append({
            'id_pregunta': pregunta_obj.id_pregunta,
            'numero': pregunta_obj.numero_pregunta,
            'dominio': pregunta_obj.dominio,
            'pregunta': pregunta_obj.pregunta,
            'opcion_a': pregunta_obj.opcion_a,
            'opcion_b': pregunta_obj.opcion_b,
            'opcion_c': pregunta_obj.opcion_c,
            'opcion_d': pregunta_obj.opcion_d,
            'respuesta_usuario': detalle_obj.respuesta_usuario,
            'id_detalle': detalle_obj.id_detalle
        })
    
    # Pregunta actual (de sesión o primera sin responder)
    pregunta_actual = sesion.pregunta_actual
    if pregunta_actual > len(preguntas):
        pregunta_actual = 1
    
    return render_template('evaluacion/evaluacion.html',
                         evaluacion=evaluacion,
                         sesion=sesion,
                         preguntas=preguntas,
                         pregunta_actual=pregunta_actual,
                         tiempo_restante=sesion.tiempo_restante_actual,
                         title=f'Evaluación #{id}')

@evaluacion_bp.route('/api/<int:id>/respuesta', methods=['POST'])
@login_required
def guardar_respuesta(id):
    """API para guardar respuesta (AJAX)"""
    evaluacion = Evaluacion.query.get_or_404(id)
    
    # Verificar ownership
    if evaluacion.id_usuario != current_user.id_usuario:
        return jsonify({'error': 'No autorizado'}), 403
    
    if evaluacion.esta_finalizada:
        return jsonify({'error': 'Evaluación ya finalizada'}), 400
    
    data = request.get_json()
    id_pregunta = data.get('id_pregunta')
    respuesta = data.get('respuesta')  # 'A', 'B', 'C', 'D'
    
    if not id_pregunta or respuesta not in ['A', 'B', 'C', 'D']:
        return jsonify({'error': 'Datos inválidos'}), 400
    
    # Buscar detalle
    detalle = DetalleEvaluacion.query.filter_by(
        id_evaluacion=id,
        id_pregunta=id_pregunta
    ).first()
    
    if not detalle:
        return jsonify({'error': 'Pregunta no encontrada'}), 404
    
    # Obtener respuesta correcta
    pregunta = BancoPregunta.query.get(id_pregunta)
    es_correcta = (respuesta == pregunta.respuesta_correcta)
    
    # Actualizar detalle
    detalle.respuesta_usuario = respuesta
    detalle.es_correcta = es_correcta
    detalle.fecha_respuesta = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'es_correcta': es_correcta
    })

@evaluacion_bp.route('/api/<int:id>/actualizar_pregunta', methods=['POST'])
@login_required
def actualizar_pregunta_actual(id):
    """API para actualizar pregunta actual en sesión"""
    evaluacion = Evaluacion.query.get_or_404(id)
    
    if evaluacion.id_usuario != current_user.id_usuario:
        return jsonify({'error': 'No autorizado'}), 403
    
    data = request.get_json()
    numero_pregunta = data.get('numero_pregunta')
    
    max_preguntas = evaluacion.preguntas_totales or Config.PREGUNTAS_TOTALES
    if not numero_pregunta or numero_pregunta < 1 or numero_pregunta > max_preguntas:
        return jsonify({'error': 'Número de pregunta inválido'}), 400
    
    sesion = evaluacion.sesion
    if sesion:
        sesion.pregunta_actual = numero_pregunta
        db.session.commit()
    
    return jsonify({'success': True})

@evaluacion_bp.route('/<int:id>/finalizar', methods=['GET', 'POST'])
@login_required
def finalizar(id):
    """Finalizar evaluación y calcular resultado"""
    evaluacion = Evaluacion.query.get_or_404(id)
    
    # Verificar ownership
    if evaluacion.id_usuario != current_user.id_usuario:
        flash('No autorizado', 'danger')
        return redirect(url_for('evaluacion.dashboard'))
    
    if evaluacion.esta_finalizada:
        return redirect(url_for('evaluacion.resultado', id=id))
    
    # Calcular resultados
    total_respondidas = DetalleEvaluacion.query.filter_by(
        id_evaluacion=id
    ).filter(
        DetalleEvaluacion.respuesta_usuario.isnot(None)
    ).count()
    
    correctas = DetalleEvaluacion.query.filter_by(
        id_evaluacion=id,
        es_correcta=True
    ).count()
    
    incorrectas = total_respondidas - correctas
    
    total_preguntas = evaluacion.preguntas_totales or Config.PREGUNTAS_TOTALES
    pct_minimo = Config.FOUNDATION_PORCENTAJE_APROBACION if evaluacion.es_foundation else Config.PORCENTAJE_APROBACION
    porcentaje = (correctas / total_preguntas * 100) if total_preguntas > 0 else 0
    aprobado = porcentaje >= pct_minimo
    
    # Calcular duración
    sesion = evaluacion.sesion
    duracion = 0
    if sesion:
        duracion = int((datetime.utcnow() - sesion.inicio_timer).total_seconds() / 60)
        sesion.esta_activa = False
    
    # Actualizar evaluación
    evaluacion.fecha_finalizacion = datetime.utcnow()
    evaluacion.preguntas_correctas = correctas
    evaluacion.preguntas_incorrectas = incorrectas
    evaluacion.puntaje_total = correctas
    evaluacion.porcentaje = porcentaje
    evaluacion.aprobado = aprobado
    evaluacion.estado = 'Aprobada' if aprobado else 'Reprobada'
    evaluacion.duracion_minutos = duracion
    
    db.session.commit()
    
    flash(f'Evaluación finalizada. Resultado: {"APROBADO" if aprobado else "REPROBADO"} ({porcentaje:.1f}%)', 
          'success' if aprobado else 'warning')
    
    return redirect(url_for('evaluacion.resultado', id=id))

@evaluacion_bp.route('/<int:id>/resultado')
@login_required
def resultado(id):
    """Ver resultado de evaluación"""
    evaluacion = Evaluacion.query.get_or_404(id)
    
    # Verificar ownership
    if evaluacion.id_usuario != current_user.id_usuario:
        flash('No autorizado', 'danger')
        return redirect(url_for('evaluacion.dashboard'))
    
    if not evaluacion.esta_finalizada:
        flash('La evaluación aún no ha sido finalizada', 'warning')
        return redirect(url_for('evaluacion.realizar', id=id))
    
    # Estadísticas por dominio
    stats_dominio = db.session.query(
        BancoPregunta.dominio,
        func.count(DetalleEvaluacion.id_detalle).label('total'),
        func.sum(db.case((DetalleEvaluacion.es_correcta == True, 1), else_=0)).label('correctas')
    ).join(
        DetalleEvaluacion, BancoPregunta.id_pregunta == DetalleEvaluacion.id_pregunta
    ).filter(
        DetalleEvaluacion.id_evaluacion == id
    ).group_by(
        BancoPregunta.dominio
    ).all()
    
    estadisticas = []
    for dominio, total, correctas in stats_dominio:
        porcentaje = (correctas / total * 100) if total > 0 else 0
        estadisticas.append({
            'dominio': dominio,
            'total': total,
            'correctas': correctas,
            'porcentaje': porcentaje
        })
    
    return render_template('evaluacion/resultado.html',
                         evaluacion=evaluacion,
                         estadisticas=estadisticas,
                         title=f'Resultado - Evaluación #{id}')

@evaluacion_bp.route('/<int:id>/detalles')
@login_required
def ver_detalles(id):
    """Ver detalles de todas las preguntas con retroalimentación"""
    evaluacion = Evaluacion.query.get_or_404(id)
    
    # Verificar ownership
    if evaluacion.id_usuario != current_user.id_usuario:
        flash('No autorizado', 'danger')
        return redirect(url_for('evaluacion.dashboard'))
    
    if not evaluacion.esta_finalizada:
        flash('Debes finalizar la evaluación primero', 'warning')
        return redirect(url_for('evaluacion.realizar', id=id))
    
    # Obtener todas las preguntas con respuestas
    detalles = db.session.query(
        BancoPregunta, DetalleEvaluacion
    ).join(
        DetalleEvaluacion, BancoPregunta.id_pregunta == DetalleEvaluacion.id_pregunta
    ).filter(
        DetalleEvaluacion.id_evaluacion == id
    ).order_by(
        BancoPregunta.numero_pregunta
    ).all()
    
    preguntas_detalle = []
    for pregunta, detalle in detalles:
        preguntas_detalle.append({
            'numero': pregunta.numero_pregunta,
            'dominio': pregunta.dominio,
            'pregunta': pregunta.pregunta,
            'opcion_a': pregunta.opcion_a,
            'opcion_b': pregunta.opcion_b,
            'opcion_c': pregunta.opcion_c,
            'opcion_d': pregunta.opcion_d,
            'respuesta_correcta': pregunta.respuesta_correcta,
            'respuesta_usuario': detalle.respuesta_usuario,
            'es_correcta': detalle.es_correcta,
            'retroalimentacion': pregunta.retroalimentacion,
            'retro_a': pregunta.retroalimentacion_a,
            'retro_b': pregunta.retroalimentacion_b,
            'retro_c': pregunta.retroalimentacion_c,
            'retro_d': pregunta.retroalimentacion_d,
            'referencia': pregunta.referencia_norma
        })
    
    return render_template('evaluacion/detalles.html',
                         evaluacion=evaluacion,
                         preguntas=preguntas_detalle,
                         title=f'Detalles - Evaluación #{id}')

@evaluacion_bp.route('/api/<int:id>/tiempo_restante')
@login_required
def obtener_tiempo_restante(id):
    """API para obtener tiempo restante (polling desde JS)"""
    evaluacion = Evaluacion.query.get_or_404(id)
    
    if evaluacion.id_usuario != current_user.id_usuario:
        return jsonify({'error': 'No autorizado'}), 403
    
    sesion = evaluacion.sesion
    if not sesion:
        return jsonify({'error': 'Sesión no encontrada'}), 404
    
    tiempo_restante = sesion.tiempo_restante_actual
    
    # Si el tiempo se acabó, finalizar automáticamente
    if tiempo_restante <= 0 and sesion.esta_activa:
        sesion.esta_activa = False
        db.session.commit()
        return jsonify({
            'tiempo_restante': 0,
            'tiempo_agotado': True
        })
    
    return jsonify({
        'tiempo_restante': tiempo_restante,
        'tiempo_agotado': False
    })
