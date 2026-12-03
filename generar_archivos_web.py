"""
Script para generar archivos faltantes del portal web ISO 27001
Ejecutar: python generar_archivos_web.py
"""
import os

# Directorio base
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Archivos a crear
ARCHIVOS = {
    # Templates evaluación
    'app/templates/evaluacion/nueva.html': '''{% extends "base.html" %}
{% block content %}
<div class="container my-5">
    <div class="row justify-content-center">
        <div class="col-lg-8">
            <div class="card shadow">
                <div class="card-header bg-primary text-white">
                    <h3 class="mb-0"><i class="fas fa-clipboard-check"></i> Nueva Evaluación</h3>
                </div>
                <div class="card-body p-5">
                    <h4 class="mb-4">Instrucciones</h4>
                    <ul class="list-unstyled">
                        <li class="mb-3"><i class="fas fa-check-circle text-success"></i> 
                            <strong>{{ total_preguntas }} preguntas</strong> de opción múltiple
                        </li>
                        <li class="mb-3"><i class="fas fa-clock text-warning"></i> 
                            <strong>{{ tiempo_minutos }} minutos</strong> de duración
                        </li>
                        <li class="mb-3"><i class="fas fa-trophy text-primary"></i> 
                            <strong>≥ {{ porcentaje_aprobacion }}%</strong> para aprobar
                        </li>
                        <li class="mb-3"><i class="fas fa-save text-info"></i> 
                            Tus respuestas se guardan automáticamente
                        </li>
                    </ul>
                    <div class="alert alert-warning">
                        <i class="fas fa-exclamation-triangle"></i> 
                        Una vez iniciada, el timer comenzará inmediatamente.
                    </div>
                    <form method="POST" class="mt-4">
                        <div class="d-grid gap-2">
                            <button type="submit" class="btn btn-primary btn-lg">
                                <i class="fas fa-play-circle"></i> Comenzar Evaluación
                            </button>
                            <a href="{{ url_for('evaluacion.dashboard') }}" class="btn btn-outline-secondary">
                                <i class="fas fa-arrow-left"></i> Volver
                            </a>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    # CSS principal
    'app/static/css/main.css': '''/* Estilos principales ISO 27001 Portal */
body {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
}
main {
    flex: 1;
}
.hero-section {
    background: linear-gradient(135deg, #0d47a1 0%, #1976d2 100%);
}
.card {
    border: none;
    border-radius: 10px;
}
.btn {
    border-radius: 5px;
}
footer {
    margin-top: auto;
}''',

    # Otros templates necesarios
    'app/templates/evaluacion/resultado.html': '''{% extends "base.html" %}
{% block content %}
<div class="container my-5">
    <div class="row">
        <div class="col-12">
            <div class="card shadow-lg">
                <div class="card-header {% if evaluacion.aprobado %}bg-success{% else %}bg-danger{% endif %} text-white text-center py-4">
                    <h2 class="mb-0">
                        {% if evaluacion.aprobado %}
                            <i class="fas fa-check-circle fa-3x mb-3"></i><br>
                            ¡APROBADO!
                        {% else %}
                            <i class="fas fa-times-circle fa-3x mb-3"></i><br>
                            REPROBADO
                        {% endif %}
                    </h2>
                    <h1 class="display-3">{{ '%.1f' | format(evaluacion.porcentaje) }}%</h1>
                    <p class="mb-0">{{ evaluacion.preguntas_correctas }} correctas de {{ evaluacion.preguntas_totales }}</p>
                </div>
                <div class="card-body p-4">
                    <h5>Estadísticas por Dominio:</h5>
                    <table class="table">
                        <thead><tr><th>Dominio</th><th>Correctas</th><th>Total</th><th>%</th></tr></thead>
                        <tbody>
                            {% for stat in estadisticas %}
                            <tr>
                                <td>{{ stat.dominio }}</td>
                                <td>{{ stat.correctas }}</td>
                                <td>{{ stat.total }}</td>
                                <td>{{ '%.0f' | format(stat.porcentaje) }}%</td>
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                    <div class="text-center mt-4">
                        <a href="{{ url_for('evaluacion.ver_detalles', id=evaluacion.id_evaluacion) }}" class="btn btn-primary">
                            <i class="fas fa-list"></i> Ver Respuestas Detalladas
                        </a>
                        <a href="{{ url_for('evaluacion.dashboard') }}" class="btn btn-secondary">
                            <i class="fas fa-home"></i> Volver al Dashboard
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'app/templates/resultados/historial.html': '''{% extends "base.html" %}
{% block content %}
<div class="container my-5">
    <h2 class="mb-4"><i class="fas fa-history"></i> Historial de Evaluaciones</h2>
    {% if evaluaciones %}
    <div class="table-responsive">
        <table class="table table-striped">
            <thead><tr><th>ID</th><th>Fecha</th><th>Puntaje</th><th>Estado</th><th>Acciones</th></tr></thead>
            <tbody>
                {% for eval in evaluaciones %}
                <tr>
                    <td>#{{ eval.id_evaluacion }}</td>
                    <td>{{ eval.fecha_evaluacion.strftime('%d/%m/%Y %H:%M') }}</td>
                    <td>{{ '%.1f' | format(eval.porcentaje or 0) }}%</td>
                    <td>
                        {% if eval.aprobado %}<span class="badge bg-success">APROBADO</span>
                        {% elif eval.aprobado == False %}<span class="badge bg-danger">REPROBADO</span>
                        {% else %}<span class="badge bg-warning">{{ eval.estado }}</span>{% endif %}
                    </td>
                    <td>
                        {% if eval.esta_finalizada %}
                        <a href="{{ url_for('evaluacion.resultado', id=eval.id_evaluacion) }}" class="btn btn-sm btn-primary">Ver</a>
                        {% endif %}
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    {% else %}
    <p class="text-muted">No hay evaluaciones aún.</p>
    {% endif %}
</div>
{% endblock %}'''
}

def crear_archivos():
    """Crear todos los archivos"""
    for ruta, contenido in ARCHIVOS.items():
        filepath = os.path.join(BASE_DIR, ruta)
        
        # Crear directorio si no existe
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        # Escribir archivo
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(contenido)
        
        print(f"✓ Creado: {ruta}")
    
    print(f"\n✅ {len(ARCHIVOS)} archivos creados exitosamente!")

if __name__ == '__main__':
    crear_archivos()
