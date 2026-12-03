#!/usr/bin/env python
"""
Punto de entrada de la aplicación Flask
"""
import os
from app import create_app, db
from app.models import Usuario, BancoPregunta, Evaluacion, DetalleEvaluacion, SesionEvaluacion

# Crear aplicación
app = create_app(os.getenv('FLASK_ENV', 'development'))

# Shell context para facilitar pruebas
@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'Usuario': Usuario,
        'BancoPregunta': BancoPregunta,
        'Evaluacion': Evaluacion,
        'DetalleEvaluacion': DetalleEvaluacion,
        'SesionEvaluacion': SesionEvaluacion
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5013, debug=True)
