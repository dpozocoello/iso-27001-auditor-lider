from flask import Blueprint

capacitacion_bp = Blueprint('capacitacion', __name__)

from app.capacitacion import routes
