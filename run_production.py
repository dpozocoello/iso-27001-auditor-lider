"""
Script para ejecutar el portal con Waitress (servidor WSGI para Windows)
Más estable que el servidor de desarrollo de Flask para uso en producción
"""
import os
import sys
from waitress import serve

# Agregar directorio al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app

def main():
    """Iniciar servidor Waitress"""
    print("="*70)
    print(" PORTAL ISO 27001:2022 - Servidor de Producción")
    print("="*70)
    print()
    
    # Crear aplicación en modo producción
    os.environ['FLASK_ENV'] = 'production'
    app = create_app('production')
    
    # Configuración del servidor
    host = '0.0.0.0'  # Escuchar en todas las interfaces
    port = 5013
    threads = 4  # Número de threads para manejar requests concurrentes
    
    print(f"Iniciando servidor Waitress...")
    print(f"Host: {host}")
    print(f"Puerto: {port}")
    print(f"Threads: {threads}")
    print()
    print(f"Portal disponible en:")
    print(f"  - http://localhost:{port}")
    print(f"  - http://127.0.0.1:{port}")
    print()
    print("Presiona CTRL+C para detener el servidor")
    print("="*70)
    print()
    
    try:
        # Iniciar servidor Waitress
        serve(
            app,
            host=host,
            port=port,
            threads=threads,
            url_scheme='http',
            ident='ISO27001Portal/1.0'
        )
    except KeyboardInterrupt:
        print("\n\nServidor detenido por el usuario")
    except Exception as e:
        print(f"\n\nError al iniciar servidor: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
