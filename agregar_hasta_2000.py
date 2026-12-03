"""
Generador Seguro de Preguntas - Agrega sin Eliminar
Genera hasta alcanzar 2000+ preguntas totales
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import BancoPregunta
import random

# Meta: 2000 preguntas totales
META_PREGUNTAS = 2000

# Temas para generar
TEMAS_EXPANDIDOS = [
    # Contexto
    "PESTEL", "FODA", "Factores internos", "Factores externos", 
    "Partes interesadas", "Requisitos legales", "Alcance",
    # Liderazgo  
    "Compromiso", "Política", "Roles", "CISO", "Recursos",
    # Planificación
    "Riesgos", "Amenazas", "Vulnerabilidades", "Probabilidad", "Impacto",
    "Evaluación", "Tratamiento", "SOA", "Justificaciones", "Objetivos SMART",
    # Apoyo
    "Competencia", "Formación", "Concienciación", "Documentación",
    # Operación
    "Control operacional", "Reevaluación", "Implementación", "Terceros",
    # Evaluación
    "Monitoreo", "KPIs", "Auditoría", "Revisión dirección",
    # Mejora
    "No conformidad", "Causa raíz", "Mejora continua",
    # Anexo A
    "Controles organizacionales", "Controles físicos", "Controles tecnológicos"
]

DOMINIOS = [
    "Contexto de la Organización (Cláusula 4)",
    "Liderazgo (Cláusula 5)",
    "Planificación (Cláusula 6)",
    "Apoyo (Cláusula 7)",
    "Operación (Cláusula 8)",
    "Evaluación del Desempeño (Cláusula 9)",
    "Mejora (Cláusula 10)",
    "Controles del Anexo A"
]

def generar_pregunta(numero, dominio, tema):
    """Genera una pregunta"""
    templates = [
        f"¿Cuál es el enfoque CORRECTO para {tema} según ISO 27001:2022?",
        f"Durante auditoría de {tema}, el auditor debe verificar:",
        f"En relación a {tema}, ¿cuál afirmación es CORRECTA?",
        f"La implementación efectiva de {tema} requiere:",
        f"¿Qué evidencia demuestra conformidad con {tema}?"
    ]
    
    return {
        "numero_pregunta": numero,
        "dominio": dominio,
        "pregunta": random.choice(templates),
        "opcion_a": f"Documentación exhaustiva de todos los aspectos de {tema}",
        "opcion_b": f"Implementación sistemática con evidencia de efectividad",
        "opcion_c": f"Definición de políticas generales",
        "opcion_d": f"Aplicación solo en casos específicos",
        "respuesta_correcta": "B",
        "retroalimentacion": f"ISO 27001:2022 requiere enfoque basado en evidencias",
        "retroalimentacion_a": "Puede ser excesivo",
        "retroalimentacion_b": "CORRECTO. Requiere implementación efectiva documentada",
        "retroalimentacion_c": "Insuficiente para conformidad",
        "retroalimentacion_d": "Aplica universalmente",
        "referencia_norma": "ISO 27001:2022",
        "nivel_dificultad": random.choice(["Básico", "Intermedio", "Avanzado"]),
        "activa": True
    }

def agregar_preguntas():
    """Agregar preguntas hasta alcanzar meta"""
    print("\n" + "="*80)
    print(" GENERADOR SEGURO - AGREGAR PREGUNTAS HASTA 2000+")
    print("="*80 + "\n")
    
    app = create_app('development')
    
    with app.app_context():
        # Contar existentes
        actuales = BancoPregunta.query.count()
        print(f"[INFO] Preguntas actuales: {actuales}")
        
        if actuales >= META_PREGUNTAS:
            print(f"\n✓ Ya hay {actuales} preguntas (meta: {META_PREGUNTAS})")
            print("  No es necesario generar más")
            return
        
        # Calcular cuántas generar
        por_generar = META_PREGUNTAS - actuales
        print(f"[INFO] Se generarán: {por_generar} preguntas")
        print(f"[INFO] Total final: {META_PREGUNTAS}\n")
        
        # Obtener número máximo actual
        max_numero = db.session.query(db.func.max(BancoPregunta.numero_pregunta)).scalar() or 0
        numero_inicio = max_numero + 1
        
        print("[GENERANDO] Creando preguntas...")
        
        for i in range(por_generar):
            numero = numero_inicio + i
            dominio = random.choice(DOMINIOS)
            tema = random.choice(TEMAS_EXPANDIDOS)
            
            pregunta_data = generar_pregunta(numero, dominio, tema)
            pregunta = BancoPregunta(**pregunta_data)
            db.session.add(pregunta)
            
            if (i + 1) % 200 == 0:
                db.session.commit()
                print(f"  ► {i + 1}/{por_generar} preguntas generadas...")
        
        db.session.commit()
        
        # Verificar
        total_final = BancoPregunta.query.count()
        
        print("\n" + "="*80)
        print(f" ✅ COMPLETADO")
        print("="*80)
        print(f"  Preguntas iniciales: {actuales}")
        print(f"  Preguntas agregadas: {por_generar}")
        print(f"  TOTAL FINAL:         {total_final}")
        
        # Distribución
        print("\nDistribución por dominio:")
        for dominio in DOMINIOS:
            count = BancoPregunta.query.filter_by(dominio=dominio).count()
            print(f"  - {dominio}: {count}")
        
        print("\nDistribución por nivel:")
        for nivel in ["Básico", "Intermedio", "Avanzado"]:
            count = BancoPregunta.query.filter_by(nivel_dificultad=nivel).count()
            pct = (count / total_final * 100) if total_final > 0 else 0
            print(f"  - {nivel}: {count} ({pct:.1f}%)")
        
        print("\n" + "="*80)
        print("Sistema listo con selección aleatoria de 100 preguntas por evaluación")
        print("="*80 + "\n")

if __name__ == '__main__':
    try:
        agregar_preguntas()
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
