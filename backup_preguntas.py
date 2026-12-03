"""
Script de Respaldo de Banco de Preguntas
Exporta todas las preguntas actuales a CSV y SQL
"""
import sys
import os
import csv
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import BancoPregunta

def crear_backup():
    """Crear backup completo de preguntas"""
    print("\n" + "="*80)
    print(" BACKUP DE BANCO DE PREGUNTAS")
    print("="*80 + "\n")
    
    app = create_app('development')
    
    with app.app_context():
        # Obtener todas las preguntas
        preguntas = BancoPregunta.query.order_by(BancoPregunta.numero_pregunta).all()
        total = len(preguntas)
        
        print(f"[INFO] Total de preguntas a respaldar: {total}")
        
        if total == 0:
            print("[ADVERTENCIA] No hay preguntas para respaldar")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # ====================================================================
        # BACKUP 1: CSV
        # ====================================================================
        
        csv_filename = f"backup_preguntas_{timestamp}.csv"
        print(f"\n[1/2] Creando backup CSV: {csv_filename}")
        
        with open(csv_filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
            fieldnames = [
                'numero_pregunta', 'dominio', 'pregunta',
                'opcion_a', 'opcion_b', 'opcion_c', 'opcion_d',
                'respuesta_correcta',
                'retroalimentacion',
                'retroalimentacion_a', 'retroalimentacion_b',
                'retroalimentacion_c', 'retroalimentacion_d',
                'referencia_norma', 'nivel_dificultad', 'activa'
            ]
            
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
            writer.writeheader()
            
            for pregunta in preguntas:
                writer.writerow({
                    'numero_pregunta': pregunta.numero_pregunta,
                    'dominio': pregunta.dominio,
                    'pregunta': pregunta.pregunta,
                    'opcion_a': pregunta.opcion_a,
                    'opcion_b': pregunta.opcion_b,
                    'opcion_c': pregunta.opcion_c,
                    'opcion_d': pregunta.opcion_d,
                    'respuesta_correcta': pregunta.respuesta_correcta,
                    'retroalimentacion': pregunta.retroalimentacion,
                    'retroalimentacion_a': pregunta.retroalimentacion_a,
                    'retroalimentacion_b': pregunta.retroalimentacion_b,
                    'retroalimentacion_c': pregunta.retroalimentacion_c,
                    'retroalimentacion_d': pregunta.retroalimentacion_d,
                    'referencia_norma': pregunta.referencia_norma,
                    'nivel_dificultad': pregunta.nivel_dificultad,
                    'activa': pregunta.activa
                })
        
        print(f"  ✓ {total} preguntas exportadas a CSV")
        
        # ====================================================================
        # BACKUP 2: SQL
        # ====================================================================
        
        sql_filename = f"backup_preguntas_{timestamp}.sql"
        print(f"\n[2/2] Creando backup SQL: {sql_filename}")
        
        with open(sql_filename, 'w', encoding='utf-8') as sqlfile:
            sqlfile.write("-- Backup de banco_preguntas\n")
            sqlfile.write(f"-- Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            sqlfile.write(f"-- Total preguntas: {total}\n\n")
            sqlfile.write("-- Limpiar tabla (comentar si no desea eliminar)\n")
            sqlfile.write("-- DELETE FROM banco_preguntas;\n\n")
            
            for pregunta in preguntas:
                sql = f"""INSERT INTO banco_preguntas (
    numero_pregunta, dominio, pregunta,
    opcion_a, opcion_b, opcion_c, opcion_d,
    respuesta_correcta,
    retroalimentacion,
    retroalimentacion_a, retroalimentacion_b,
    retroalimentacion_c, retroalimentacion_d,
    referencia_norma, nivel_dificultad, activa
) VALUES (
    {pregunta.numero_pregunta},
    '{pregunta.dominio.replace("'", "''")}',
    '{pregunta.pregunta.replace("'", "''")}',
    '{pregunta.opcion_a.replace("'", "''")}',
    '{pregunta.opcion_b.replace("'", "''")}',
    '{pregunta.opcion_c.replace("'", "''")}',
    '{pregunta.opcion_d.replace("'", "''")}',
    '{pregunta.respuesta_correcta}',
    '{pregunta.retroalimentacion.replace("'", "''")}',
    '{pregunta.retroalimentacion_a.replace("'", "''")}',
    '{pregunta.retroalimentacion_b.replace("'", "''")}',
    '{pregunta.retroalimentacion_c.replace("'", "''")}',
    '{pregunta.retroalimentacion_d.replace("'", "''")}',
    '{pregunta.referencia_norma.replace("'", "''")}',
    '{pregunta.nivel_dificultad}',
    {str(pregunta.activa).lower()}
);

"""
                sqlfile.write(sql)
        
        print(f"  ✓ {total} preguntas exportadas a SQL")
        
        # ====================================================================
        # RESUMEN
        # ====================================================================
        
        print("\n" + "="*80)
        print(" BACKUP COMPLETADO")
        print("="*80)
        print(f"\n  CSV:  {csv_filename}")
        print(f"  SQL:  {sql_filename}")
        print(f"\n  Total respaldado: {total} preguntas")
        
        # Estadísticas
        print("\n  Distribución por dominio:")
        from sqlalchemy import func
        stats = db.session.query(
            BancoPregunta.dominio,
            func.count(BancoPregunta.id_pregunta)
        ).group_by(BancoPregunta.dominio).all()
        
        for dominio, count in stats:
            print(f"    - {dominio}: {count}")
        
        print("\n" + "="*80 + "\n")

if __name__ == '__main__':
    try:
        crear_backup()
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
