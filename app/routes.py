"""
Rutas principales (landing page, etc)
"""
from flask import Blueprint, render_template
from flask_login import current_user

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Landing page"""
    if current_user.is_authenticated:
        return redirect(url_for('evaluacion.dashboard'))
    return render_template('index.html', title='Sistema de Certificación ISO 27001:2022')

from flask import redirect, url_for
