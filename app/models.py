"""
Modelos de base de datos usando SQLAlchemy
"""
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    """Cargar usuario por ID para Flask-Login"""
    return Usuario.query.get(int(user_id))

class Usuario(UserMixin, db.Model):
    """Modelo de Usuario"""
    __tablename__ = 'usuarios'
    
    id_usuario = db.Column(db.Integer, primary_key=True)
    nombre_completo = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False, index=True)
    organizacion = db.Column(db.String(200))
    password_hash = db.Column(db.String(255))
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)
    activo = db.Column(db.Boolean, default=True)
    last_login = db.Column(db.DateTime)
    
    # Relaciones
    evaluaciones = db.relationship('Evaluacion', backref='usuario', lazy='dynamic', cascade='all, delete-orphan')
    notas_capacitacion = db.relationship('NotaCapacitacion', backref='usuario', lazy='dynamic', cascade='all, delete-orphan')
    
    def get_id(self):
        """Override para Flask-Login"""
        return str(self.id_usuario)
    
    def set_password(self, password):
        """Hashear y guardar contraseña"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verificar contraseña"""
        if not self.password_hash:
            return False
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<Usuario {self.email}>'

class BancoPregunta(db.Model):
    """Modelo de Preguntas"""
    __tablename__ = 'banco_preguntas'
    
    id_pregunta = db.Column(db.Integer, primary_key=True)
    dominio = db.Column(db.String(100), nullable=False, index=True)
    numero_pregunta = db.Column(db.Integer, unique=True, nullable=False)
    pregunta = db.Column(db.Text, nullable=False)
    opcion_a = db.Column(db.Text, nullable=False)
    opcion_b = db.Column(db.Text, nullable=False)
    opcion_c = db.Column(db.Text, nullable=False)
    opcion_d = db.Column(db.Text, nullable=False)
    respuesta_correcta = db.Column(db.String(1), nullable=False)
    retroalimentacion = db.Column(db.Text)
    retroalimentacion_a = db.Column(db.Text)
    retroalimentacion_b = db.Column(db.Text)
    retroalimentacion_c = db.Column(db.Text)
    retroalimentacion_d = db.Column(db.Text)
    referencia_norma = db.Column(db.String(50))
    nivel_dificultad = db.Column(db.String(20), default='Medio')
    activa = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Pregunta {self.numero_pregunta}>'

class Evaluacion(db.Model):
    """Modelo de Evaluación"""
    __tablename__ = 'evaluaciones'
    
    id_evaluacion = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario'), nullable=False)
    fecha_evaluacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_finalizacion = db.Column(db.DateTime)
    puntaje_total = db.Column(db.Numeric(5, 2))
    preguntas_correctas = db.Column(db.Integer)
    preguntas_incorrectas = db.Column(db.Integer)
    preguntas_totales = db.Column(db.Integer, default=100)
    porcentaje = db.Column(db.Numeric(5, 2))
    estado = db.Column(db.String(20))  # 'En Progreso', 'Finalizada', 'Aprobada', 'Reprobada'
    aprobado = db.Column(db.Boolean)
    duracion_minutos = db.Column(db.Integer)
    observaciones = db.Column(db.Text)
    
    # Relaciones
    detalles = db.relationship('DetalleEvaluacion', backref='evaluacion', lazy='dynamic', cascade='all, delete-orphan')
    sesion = db.relationship('SesionEvaluacion', backref='evaluacion', uselist=False, cascade='all, delete-orphan')
    
    @property
    def esta_en_progreso(self):
        """Verificar si la evaluación está en progreso"""
        return self.estado == 'En Progreso'
    
    @property
    def esta_finalizada(self):
        """Verificar si la evaluación está finalizada"""
        return self.estado in ['Finalizada', 'Aprobada', 'Reprobada']

    @property
    def es_foundation(self):
        """Indica si la evaluación corresponde a la modalidad ISO 27001 Foundation"""
        return bool(self.observaciones and 'MODALIDAD:foundation' in self.observaciones)

    @property
    def modalidad_label(self):
        """Nombre legible de la modalidad de evaluación"""
        return 'ISO 27001 Foundation (I27001F™)' if self.es_foundation else 'ISO 27001 Auditor Líder'
    
    def __repr__(self):
        return f'<Evaluacion {self.id_evaluacion} - {self.estado}>'

class DetalleEvaluacion(db.Model):
    """Modelo de Detalle de Evaluación (respuestas)"""
    __tablename__ = 'detalle_evaluacion'
    
    id_detalle = db.Column(db.Integer, primary_key=True)
    id_evaluacion = db.Column(db.Integer, db.ForeignKey('evaluaciones.id_evaluacion'), nullable=False)
    id_pregunta = db.Column(db.Integer, db.ForeignKey('banco_preguntas.id_pregunta'), nullable=False)
    respuesta_usuario = db.Column(db.String(1))
    es_correcta = db.Column(db.Boolean)
    tiempo_respuesta_segundos = db.Column(db.Integer)
    fecha_respuesta = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relación con pregunta
    pregunta = db.relationship('BancoPregunta', backref='respuestas')
    
    def __repr__(self):
        return f'<Detalle Eval:{self.id_evaluacion} Preg:{self.id_pregunta}>'

class SesionEvaluacion(db.Model):
    """Modelo para gestionar sesión activa de evaluación (timer, estado)"""
    __tablename__ = 'sesiones_evaluacion'
    
    id_sesion = db.Column(db.Integer, primary_key=True)
    id_evaluacion = db.Column(db.Integer, db.ForeignKey('evaluaciones.id_evaluacion'), nullable=False, unique=True)
    inicio_timer = db.Column(db.DateTime, default=datetime.utcnow)
    tiempo_restante_segundos = db.Column(db.Integer, default=7200)  # 120 minutos
    esta_activa = db.Column(db.Boolean, default=True)
    pregunta_actual = db.Column(db.Integer, default=1)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.String(255))
    
    @property
    def tiempo_transcurrido(self):
        """Calcular tiempo transcurrido desde el inicio"""
        if self.inicio_timer:
            return (datetime.utcnow() - self.inicio_timer).total_seconds()
        return 0
    
    @property
    def tiempo_restante_actual(self):
        """Calcular tiempo restante actual respetando la duración configurada de la sesión"""
        transcurrido = self.tiempo_transcurrido
        duracion_total = self.tiempo_restante_segundos or 7200
        restante = duracion_total - transcurrido
        return max(0, int(restante))
    
    def __repr__(self):
        return f'<Sesion Eval:{self.id_evaluacion}>'

class NotaCapacitacion(db.Model):
    """Modelo para guardar apuntes y notas del usuario por documento PDF"""
    __tablename__ = 'notas_capacitacion'
    
    id_nota = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario'), nullable=False)
    documento_referencia = db.Column(db.String(200), nullable=False, index=True)
    contenido = db.Column(db.Text)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_modificacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Nota User:{self.id_usuario} Doc:{self.documento_referencia}>'
