"""
Inicialización de la aplicación Flask
"""
import os
import sys
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from app.config import config

# Extensiones
db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()

def create_app(config_name='development'):
    """Factory function para crear la aplicación"""
    if getattr(sys, 'frozen', False):
        bundle_app_dir = os.path.join(sys._MEIPASS, 'app')
        app = Flask(
            __name__,
            template_folder=os.path.join(bundle_app_dir, 'templates'),
            static_folder=os.path.join(bundle_app_dir, 'static'),
        )
    else:
        app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    
    # Configurar Flask-Login
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Por favor inicie sesión para acceder a esta página.'
    login_manager.login_message_category = 'info'
    
    # Registrar blueprints
    from app.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    
    from app.evaluacion import evaluacion_bp
    app.register_blueprint(evaluacion_bp, url_prefix='/evaluacion')
    
    from app.admin import admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    from app.capacitacion import capacitacion_bp
    app.register_blueprint(capacitacion_bp, url_prefix='/capacitacion')
    
    # Ruta principal
    from app import routes
    app.register_blueprint(routes.main_bp)
    
    return app
