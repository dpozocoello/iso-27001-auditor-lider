"""
Blueprint de evaluaciones
"""
from flask import Blueprint

evaluacion_bp = Blueprint('evaluacion', __name__)

from app.evaluacion import routes
