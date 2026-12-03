"""
Script de inicialización completa del portal web
Ejecutar ANTES de iniciar la aplicación por primera vez
"""
import sys
import os

# Agregar app al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import Usuario, BancoPregunta, Evaluacion
from sqlalchemy import text

def inicializar_base_datos():
    """Inicializar base de datos con las tablas necesarias"""
    print("\n" + "="*60)
    print(" INICIALIZACION DEL PORTAL WEB ISO 27001:2022")
    print("="*60 + "\n")
    
    app = create_app('development')
    
    with app.app_context():
        print("[1/4] Conectando a la base de datos...")
        try:
            # Test conexión
            db.session.execute(text('SELECT 1'))
            print("[OK] Conexión exitosa\n")
        except Exception as e:
            print(f"[ERROR] Error de conexión: {e}")
            print("\nVerificar:")
            print("  - PostgreSQL está corriendo")
            print("  - Base de datos 'iso27001_certification' existe")
            print("  - Credenciales en app/config.py son correctas")
            return False
        
        print("[2/4] Ejecutando migración de tablas web...")
        try:
            # Leer y ejecutar migración
            migration_file = 'database/06_migracion_web.sql'
            if os.path.exists(migration_file):
                with open(migration_file, 'r', encoding='utf-8') as f:
                    sql = f.read()
                    # Ejecutar cada comando
                    for statement in sql.split(';'):
                        if statement.strip():
                            db.session.execute(text(statement))
                    db.session.commit()
                print("[OK] Migración completada\n")
            else:
                print("[WARN] Archivo de migración no encontrado, creando tablas...\n")
                # Crear tablas usando SQLAlchemy
                db.create_all()
                print("[OK] Tablas creadas\n")
        except Exception as e:
            print(f"[WARN] Advertencia en migración: {e}")
            print("  Intentando crear tablas con SQLAlchemy...")
            try:
                db.create_all()
                print("[OK] Tablas creadas\n")
            except Exception as e2:
                print(f"[ERROR] Error: {e2}\n")
                return False
        
        print("[3/4] Verificando estructura de base de datos...")
        try:
            # Verificar tablas
            usuarios_count = Usuario.query.count()
            preguntas_count = BancoPregunta.query.count()
            
            print(f"  [OK] Tabla usuarios: {usuarios_count} registros")
            print(f"  [OK] Tabla banco_preguntas: {preguntas_count} preguntas")
            
            if preguntas_count == 0:
                print("\n  [WARN] ADVERTENCIA: No hay preguntas en la base de datos")
                print("  Debes ejecutar: database/03_insert_preguntas.sql")
            elif preguntas_count < 100:
                print(f"\n  [WARN] ADVERTENCIA: Solo hay {preguntas_count} preguntas (se necesitan 100)")
            
            print()
        except Exception as e:
            print(f"  [WARN] Error en verificación: {e}\n")
        
        print("[4/4] Creando usuario de prueba (opcional)...")
        try:
            # Verificar si ya existe usuario admin
            test_user = Usuario.query.filter_by(email='admin@iso27001.com').first()
            
            if not test_user:
                test_user = Usuario(
                    nombre_completo='Administrador Sistema',
                    email='admin@iso27001.com',
                    organizacion='Sistema ISO 27001'
                )
                test_user.set_password('admin123')
                db.session.add(test_user)
                db.session.commit()
                
                print("  [OK] Usuario de prueba creado:")
                print("    Email: admin@iso27001.com")
                print("    Password: admin123")
            else:
                print("  - Usuario de prueba ya existe")
        except Exception as e:
            print(f"  [WARN] No se pudo crear usuario de prueba: {e}")
        
        print("\n" + "="*60)
        print(" [DONE] INICIALIZACION COMPLETADA")
        print("="*60)
        print("\nPróximos pasos:")
        print("  1. Si no lo hiciste, cargar las 100 preguntas:")
        print("     psql -U postgres -d iso27001_certification -f database/03_insert_preguntas.sql")
        print("\n  2. Iniciar aplicación web:")
        print("     python run.py")
        print("\n  3. Abrir navegador en:")
        print("     http://localhost:5013")
        print("\n" + "="*60 + "\n")
        
        return True

if __name__ == '__main__':
    try:
        if inicializar_base_datos():
            print("[DONE] ¡Todo listo para usar el portal web!")
        else:
            print("[ERROR] Hubo problemas en la inicialización")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n[WARN] Inicialización cancelada por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Error inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
