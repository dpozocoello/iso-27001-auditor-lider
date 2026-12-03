"""
Script para cargar preguntas de ejemplo en la base de datos
Genera 100 preguntas de ISO 27001:2022 para que el sistema funcione
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import BancoPregunta

# Dominios ISO 27001:2022
DOMINIOS = [
    "Contexto de la Organización (Cláusula 4)",
    "Liderazgo (Cláusula 5)",
    "Planificación (Cláusula 6)",
    "Soporte (Cláusula 7)",
    "Operación (Cláusula 8)",
    "Evaluación del Desempeño (Cláusula 9)",
    "Mejora (Cláusula 10)",
    "Controles del Anexo A"
]

def generar_pregunta(numero, dominio):
    """Generar una pregunta de ejemplo"""
    return {
        'numero_pregunta': numero,
        'dominio': dominio,
        'pregunta': f'Pregunta {numero}: ¿Cuál de las siguientes opciones describe mejor el requisito relacionado con {dominio} según ISO 27001:2022?',
        'opcion_a': 'La organización debe documentar todos los procesos sin excepción',
        'opcion_b': 'La organización debe establecer, implementar, mantener y mejorar continuamente un SGSI',
        'opcion_c': 'La organización solo necesita cumplir requisitos legales',
        'opcion_d': 'La organización puede elegir libremente qué controles implementar sin justificación',
        'respuesta_correcta': 'B',
        'retroalimentacion': 'La respuesta correcta enfatiza el ciclo de mejora continua del SGSI.',
        'retroalimentacion_a': 'Incorrecto. No todos los procesos requieren documentación según ISO 27001.',
        'retroalimentacion_b': 'Correcto. ISO 27001:2022 requiere establecer, implementar, mantener y mejorar continuamente un Sistema de Gestión de Seguridad de la Información (SGSI).',
        'retroalimentacion_c': 'Incorrecto. Además de requisitos legales, se deben cumplir requisitos contractuales y de negocio.',
        'retroalimentacion_d': 'Incorrecto. Los controles deben seleccionarse basándose en la evaluación de riesgos y declararse en la Declaración de Aplicabilidad.',
        'referencia_norma': 'ISO 27001:2022, Cláusula 4.4',
        'nivel_dificultad': 'Medio',
        'activa': True
    }

def cargar_preguntas():
    """Cargar 100 preguntas en la base de datos"""
    print("\n" + "="*60)
    print(" CARGANDO PREGUNTAS DE EJEMPLO - ISO 27001:2022")
    print("="*60 + "\n")
    
    app = create_app('development')
    
    with app.app_context():
        # Verificar si ya hay preguntas
        count_actual = BancoPregunta.query.count()
        print(f"Preguntas actuales en BD: {count_actual}")
        
        if count_actual >= 100:
            print("\n✓ Ya hay 100 o más preguntas en la base de datos")
            print("  No es necesario cargar más preguntas")
            return True
        
        print(f"Generando 100 preguntas de ejemplo...")
        
        # Eliminar preguntas existentes
        if count_actual > 0:
            print(f"Eliminando {count_actual} preguntas existentes...")
            BancoPregunta.query.delete()
            db.session.commit()
        
        # Generar y cargar 100 preguntas
        preguntas_creadas = 0
        
        for i in range(1, 101):
            # Distribuir preguntas entre dominios
            dominio_index = (i - 1) % len(DOMINIOS)
            dominio = DOMINIOS[dominio_index]
            
            # Generar pregunta
            datos_pregunta = generar_pregunta(i, dominio)
            
            # Crear objeto
            pregunta = BancoPregunta(**datos_pregunta)
            db.session.add(pregunta)
            
            preguntas_creadas += 1
            
            # Commit cada 20 preguntas
            if preguntas_creadas % 20 == 0:
                db.session.commit()
                print(f"  ✓ {preguntas_creadas} preguntas creadas...")
        
        # Commit final
        db.session.commit()
        
        # Verificar
        total = BancoPregunta.query.count()
        activas = BancoPregunta.query.filter_by(activa=True).count()
        
        print("\n" + "="*60)
        print(" ✅ PREGUNTAS CARGADAS EXITOSAMENTE")
        print("="*60)
        print(f"  Total de preguntas: {total}")
        print(f"  Preguntas activas: {activas}")
        print(f"\nDistribución por dominio:")
        
        for dominio in DOMINIOS:
            count = BancoPregunta.query.filter_by(dominio=dominio).count()
            print(f"  - {dominio}: {count} preguntas")
        
        print("\n" + "="*60)
        print("¡El sistema está listo para realizar evaluaciones!")
        print("="*60 + "\n")
        
        return True

if __name__ == '__main__':
    try:
        if cargar_preguntas():
            print("✅ Proceso completado exitosamente")
        else:
            print("✗ Hubo problemas al cargar las preguntas")
            sys.exit(1)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
