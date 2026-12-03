"""
Script simplificado de instalación de base de datos ISO 27001
Ejecuta los scripts SQL necesarios en orden
"""

import psycopg2
import os

# Configuración
DB_HOST = 'localhost'
DB_PORT = 5432
DB_USER = 'postgres'
DB_PASS = 'root123'
DB_NAME = 'iso27001_certification_v1_2'

print("\n" + "="*70)
print(" INSTALACIÓN BASE DE DATOS ISO 27001:2022")
print("="*70 + "\n")

# Paso 1: Verificar conexión a PostgreSQL
print("[1/4] Verificando conexión a PostgreSQL...")
try:
    conn_postgres = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASS,
        database='postgres'
    )
    conn_postgres.autocommit = True
    print("[OK] Conectado a PostgreSQL\n")
except Exception as e:
    print(f"[ERROR] Error: {e}")
    print("\nVerifique que PostgreSQL esté ejecutándose con:")
    print("  Get-Service -Name '*postgres*'")
    exit(1)

# Paso 2: Crear base de datos
print("[2/4] Creando base de datos...")
try:
    cur = conn_postgres.cursor()
    cur.execute("DROP DATABASE IF EXISTS iso27001_certification_v1_2")
    cur.execute("CREATE DATABASE iso27001_certification_v1_2")
    cur.close()
    conn_postgres.close()
    print("[OK] Base de datos 'iso27001_certification_v1_2' creada\n")
except Exception as e:
    print(f"[ERROR] Error: {e}")
    exit(1)

# Paso 3: Conectar a nueva BD y ejecutar scripts
print("[3/4] Conectando a iso27001_certification_v1_2...")
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASS,
        database=DB_NAME
    )
    conn.autocommit = True
    print("[OK] Conectado\n")
except Exception as e:
    print(f"[ERROR] Error: {e}")
    exit(1)

# Ejecutar scripts SQL
scripts = [
    'database/02_create_schema.sql',
    'database/04_funciones_evaluacion.sql',
    'database/05_datos_ejemplo.sql'
]

cur = conn.cursor()

for script_path in scripts:
    if os.path.exists(script_path):
        print(f"Ejecutando {os.path.basename(script_path)}...")
        try:
            with open(script_path, 'r', encoding='utf-8') as f:
                sql = f.read()
                cur.execute(sql)
            print(f"  [OK] Completado")
        except Exception as e:
            print(f"  [WARN] Advertencia: {str(e)[:100]}...")
            # Continuar con el siguiente script
    else:
        print(f"  [WARN] No encontrado: {script_path}")

# Paso 4: Verificar instalación
print("\n[4/4] Verificando instalación...")
try:
    # Contar tablas
    cur.execute("""
        SELECT COUNT(*) FROM information_schema.tables 
        WHERE table_schema = 'public' AND table_type = 'BASE TABLE'
    """)
    tablas = cur.fetchone()[0]
    print(f"  [OK] Tablas: {tablas}")
    
    # Contar funciones
    cur.execute("""
        SELECT COUNT(*) FROM information_schema.routines 
        WHERE routine_schema = 'public'
    """)
    funciones = cur.fetchone()[0]
    print(f"  [OK] Funciones: {funciones}")
    
    # Verificar datos de ejemplo
    cur.execute("SELECT COUNT(*) FROM usuarios")
    usuarios = cur.fetchone()[0]
    print(f"  [OK] Usuarios de ejemplo: {usuarios}")
    
    cur.execute("SELECT COUNT(*) FROM evaluaciones")
    evals = cur.fetchone()[0]
    print(f"  [OK] Evaluaciones de ejemplo: {evals}")
    
except Exception as e:
    print(f"  [WARN] Error en verificación: {e}")

cur.close()
conn.close()

print("\n" + "="*70)
print(" [OK] INSTALACIÓN COMPLETADA")
print("="*70)
print("\nNOTA IMPORTANTE:")
print("  Las 100 preguntas deben cargarse manualmente ejecutando:")
print("  database/03_insert_preguntas.sql")
print("\nPara probar el sistema:")
print("  python generador_reportes_pdf.py --evaluacion_id 1")
print("\n" + "="*70 + "\n")
