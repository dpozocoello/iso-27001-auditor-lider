"""
Rutas de autenticación
"""
from datetime import datetime
from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from app.auth import auth_bp
from app.auth.forms import LoginForm, RegistroForm
from app.models import Usuario
from app import db

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Página de inicio de sesión"""
    if current_user.is_authenticated:
        return redirect(url_for('evaluacion.dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        usuario = Usuario.query.filter_by(email=form.email.data.lower()).first()
        
        if usuario is None or not usuario.check_password(form.password.data):
            flash('Email o contraseña incorrectos', 'danger')
            return redirect(url_for('auth.login'))
        
        if not usuario.activo:
            flash('Tu cuenta está desactivada. Contacta al administrador.', 'warning')
            return redirect(url_for('auth.login'))
        
        # Actualizar last_login
        usuario.last_login = datetime.utcnow()
        db.session.commit()
        
        login_user(usuario, remember=form.remember_me.data)
        flash(f'¡Bienvenido, {usuario.nombre_completo}!', 'success')
        
        # Redirigir a página solicitada o dashboard
        next_page = request.args.get('next')
        if next_page:
            return redirect(next_page)
        return redirect(url_for('evaluacion.dashboard'))
    
    return render_template('auth/login.html', form=form, title='Iniciar Sesión')

@auth_bp.route('/registro', methods=['GET', 'POST'])
def registro():
    """Página de registro"""
    if current_user.is_authenticated:
        return redirect(url_for('evaluacion.dashboard'))
    
    form = RegistroForm()
    if form.validate_on_submit():
        # Crear nuevo usuario
        usuario = Usuario(
            nombre_completo=form.nombre_completo.data,
            email=form.email.data.lower(),
            organizacion=form.organizacion.data if form.organizacion.data else None
        )
        usuario.set_password(form.password.data)
        
        db.session.add(usuario)
        db.session.commit()
        
        flash(f'¡Registro exitoso! Bienvenido, {usuario.nombre_completo}', 'success')
        
        # Login automático
        login_user(usuario)
        return redirect(url_for('evaluacion.dashboard'))
    
    return render_template('auth/registro.html', form=form, title='Registro')

@auth_bp.route('/logout')
def logout():
    """Cerrar sesión"""
    logout_user()
    flash('Has cerrado sesión exitosamente', 'info')
    return redirect(url_for('main.index'))
