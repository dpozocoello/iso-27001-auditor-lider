"""
Script de Carga de Preguntas desde CSV
Lee archivo CSV y carga preguntas a base de datos
"""
import sys
import os
import csv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import BancoPregunta
from sqlalchemy import text

def cargar_desde_csv(archivo_csv, limpiar=False):
    """Cargar preguntas desde archivo CSV"""
    print("\n" + "="*80)
    print(f" CARGANDO PREGUNTAS DESDE CSV: {archivo_csv}")
    print("="*80 + "\n")
    
    if not os.path.exists(archivo_csv):
        print(f"Error: Archivo {archivo_csv} no encontrado")
        return
    
    app = create_app('development')
    
    with app.app_context():
        # Limpiar si se solicita
        if limpiar:
            print("[ADVERTENCIA] Eliminando preguntas existentes...")
            # Eliminar registros dependientes primero
            try:
                db.session.execute(text("DELETE FROM detalle_evaluacion"))
                db.session.execute(text("DELETE FROM sesiones_evaluacion"))
                db.session.execute(text("DELETE FROM evaluaciones"))
                db.session.commit()
                print("  OK Tablas dependientes limpiadas")
            except Exception as e:
                db.session.rollback()
                print(f"  Advertencia: No se pudieron limpiar tablas dependientes: {e}")

            count = BancoPregunta.query.count()
            BancoPregunta.query.delete()
            db.session.commit()
            print(f"  OK {count} preguntas eliminadas\n")
        
        # Leer CSV
        print(f"[1/3] Leyendo archivo CSV...")
        with open(archivo_csv, 'r', encoding='utf-8-sig') as csvfile:
            reader = csv.DictReader(csvfile)
            preguntas_data = list(reader)
        
        total_csv = len(preguntas_data)
        print(f"  OK {total_csv} preguntas encontradas en CSV\n")
        
        # Insertar en base de datos
        print("[2/3] Insertando en base de datos...")
        
        # Obtener número máximo actual para no duplicar
        max_numero = db.session.query(db.func.max(BancoPregunta.numero_pregunta)).scalar() or 0
        
        cargadas = 0
        errores = 0
        
        for row in preguntas_data:
            try:
                # Convertir activa a booleano
                activa = row['activa'].lower() in ['true', '1', 'yes', 'si', 'sí']
                
                # Ajustar número si ya existe
                numero = int(row['numero_pregunta'])
                if numero <= max_numero:
                    numero = max_numero + cargadas + 1
                
                pregunta = BancoPregunta(
                    numero_pregunta=numero,
                    dominio=row['dominio'],
                    pregunta=row['pregunta'],
                    opcion_a=row['opcion_a'],
                    opcion_b=row['opcion_b'],
                    opcion_c=row['opcion_c'],
                    opcion_d=row['opcion_d'],
                    respuesta_correcta=row['respuesta_correcta'],
                    retroalimentacion=row['retroalimentacion'],
                    retroalimentacion_a=row['retroalimentacion_a'],
                    retroalimentacion_b=row['retroalimentacion_b'],
                    retroalimentacion_c=row['retroalimentacion_c'],
                    retroalimentacion_d=row['retroalimentacion_d'],
                    referencia_norma=row['referencia_norma'],
                    nivel_dificultad=row['nivel_dificultad'],
                    activa=activa
                )
                
                db.session.add(pregunta)
                cargadas += 1
                
                if cargadas % 50 == 0:
                    db.session.commit()
                    print(f"  -> {cargadas}/{total_csv} preguntas cargadas...")
                    
            except Exception as e:
                errores += 1
                # print(f"  Error en pregunta {row.get('numero_pregunta', '?')}: {e}") # Reduce noise
        
        # Commit final
        db.session.commit()
        
        # Verificar
        print(f"\n[3/3] Verificando...")
        total_bd = BancoPregunta.query.count()
        
        print("\n" + "="*80)
        print(" CARGA COMPLETADA")
        print("="*80)
        print(f"\n  Preguntas en CSV:      {total_csv}")
        print(f"  Preguntas cargadas:    {cargadas}")
        print(f"  Errores:               {errores}")
        print(f"  TOTAL EN BD:           {total_bd}")
        
        # Distribución
        print("\n  Distribución por dominio:")
        from sqlalchemy import func
        stats = db.session.query(
            BancoPregunta.dominio,
            func.count(BancoPregunta.id_pregunta)
        ).group_by(BancoPregunta.dominio).all()
        
        for dominio, count in stats:
            print(f"    - {dominio}: {count}")
        
        print("\n  Distribución por nivel:")
        stats_nivel = db.session.query(
            BancoPregunta.nivel_dificultad,
            func.count(BancoPregunta.id_pregunta)
        ).group_by(BancoPregunta.nivel_dificultad).all()
        
        for nivel, count in stats_nivel:
            print(f"    - {nivel}: {count}")
        
        print("\n" + "="*80 + "\n")

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Cargar preguntas desde CSV')
    parser.add_argument('archivo', nargs='?', default='preguntas_profesionales_300.csv',
                       help='Archivo CSV a cargar (default: preguntas_profesionales_300.csv)')
    parser.add_argument('--limpiar', action='store_true',
                       help='Eliminar preguntas existentes antes de cargar')
    
    args = parser.parse_args()
    
    try:
        cargar_desde_csv(args.archivo, args.limpiar)
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
