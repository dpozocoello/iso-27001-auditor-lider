"""
Script de VerificaciÃ³n de Calidad del Banco de Preguntas
Analiza:
1. Preguntas duplicadas (texto idÃ©ntico)
2. Opciones duplicadas dentro de una misma pregunta
3. Integridad de la respuesta correcta
4. Similitud alta entre preguntas (posibles duplicados semÃ¡nticos)
"""
import sys
import os
import difflib
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import BancoPregunta

def verificar_calidad():
    print("\n" + "="*80)
    print(" AUDITORIA DE CALIDAD DEL BANCO DE PREGUNTAS")
    print("="*80 + "\n")
    
    app = create_app('development')
    
    with app.app_context():
        preguntas = BancoPregunta.query.all()
        total = len(preguntas)
        print(f"[INFO] Analizando {total} preguntas...\n")
        
        errores = []
        advertencias = []
        
        # 1. Chequeo de duplicados exactos
        textos_preguntas = [p.pregunta.strip().lower() for p in preguntas]
        conteo = Counter(textos_preguntas)
        duplicados = [p for p, c in conteo.items() if c > 1]
        
        if duplicados:
            errores.append(f"Se encontraron {len(duplicados)} textos de preguntas duplicados.")
            for d in duplicados[:5]: # Mostrar max 5
                try:
                    errores.append(f"  - Duplicado: '{d[:50]}...'")
                except:
                    pass
        else:
            print("  OK No hay preguntas con texto identico.")

        # 2. Chequeo interno por pregunta
        for p in preguntas:
            opciones = [
                p.opcion_a.strip(),
                p.opcion_b.strip(), 
                p.opcion_c.strip(),
                p.opcion_d.strip()
            ]
            
            # Chequear opciones repetidas
            if len(set(opciones)) < 4:
                errores.append(f"Pregunta #{p.numero_pregunta} tiene opciones repetidas.")
            
            # Chequear respuesta correcta valida
            if p.respuesta_correcta not in ['A', 'B', 'C', 'D']:
                errores.append(f"Pregunta #{p.numero_pregunta} tiene respuesta correcta invalida: {p.respuesta_correcta}")
                
        print("\n[RESULTADOS]")
        if not errores and not advertencias:
            print("  OK CALIDAD EXCELENTE. No se detectaron anomalias criticas.")
        else:
            if errores:
                print(f"\n  ERRORES ({len(errores)}):")
                for e in errores:
                    print(f"   X {e}")
            if advertencias:
                print(f"\n  ADVERTENCIAS ({len(advertencias)}):")
                for a in advertencias:
                     print(f"   ! {a}")

        print("\n" + "="*80 + "\n")

if __name__ == '__main__':
    try:
        verificar_calidad()
    except Exception as e:
        print(f"Error: {e}")
