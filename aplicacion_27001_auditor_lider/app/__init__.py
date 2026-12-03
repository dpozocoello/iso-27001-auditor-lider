"""
Aplicación Flask v2.0 - Enhanced
"""
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from app.config import config

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()

def create_app(config_name='development'):
    """Factory function mejorada v2.0"""
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    
    # Configurar Flask-Login
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Por favor inicie sesión para acceder.'
    login_manager.login_message_category = 'info'
    
    # Registrar blueprints
    from app.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')
    
    from app.evaluacion import evaluacion_bp
    app.register_blueprint(evaluacion_bp, url_prefix='/evaluacion')
    
    from app.resultados import resultados_bp
    app.register_blueprint(resultados_bp, url_prefix='/resultados')
    
    # NUEVOS MÓDULOS v2.0
    from app.admin import admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    from app.biblioteca import biblioteca_bp
    app.register_blueprint(biblioteca_bp, url_prefix='/biblioteca')
    
    from app.isos import isos_bp
    app.register_blueprint(isos_bp, url_prefix='/isos')
    
    # Ruta principal
    from app import routes
    app.register_blueprint(routes.main_bp)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500
    
    return app
