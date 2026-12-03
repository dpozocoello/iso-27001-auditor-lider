"""
Lanzador ejecutable de escritorio para el Portal ISO/IEC 27001:2022
(ISO 27001 Foundation I27001F™ + ISO 27001 Auditor Líder PECB/IRCA + Diapositivas PPTX/PDF).
"""
import os
import socket
import sys
import threading
import time
import traceback
import webbrowser

from waitress import serve

from app import create_app


HOST = "127.0.0.1"
BIND_HOST = "0.0.0.0"
PORT = 5013
URL = f"http://localhost:{PORT}"


def _is_port_open(host, port, timeout=0.6):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def _open_browser_when_ready():
    for _ in range(40):
        if _is_port_open(HOST, PORT, timeout=0.4):
            webbrowser.open(URL)
            return
        time.sleep(0.25)
    webbrowser.open(URL)


def _configure_console(title):
    if os.name == "nt":
        try:
            import ctypes
            ctypes.windll.kernel32.SetConsoleOutputCP(65001)
            ctypes.windll.kernel32.SetConsoleTitleW(title)
        except Exception:
            pass
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def main():
    _configure_console("Portal ISO/IEC 27001:2022 — Foundation & Auditor Líder")

    print("=" * 72)
    print("  PORTAL DE CAPACITACIÓN Y CERTIFICACIÓN ISO/IEC 27001:2022")
    print("  ISO 27001 Foundation (I27001F) + ISO 27001 Auditor Líder (PECB/IRCA)")
    print("=" * 72)
    print()

    # Si ya existe una instancia corriendo en el puerto 5013, abrir navegador directamente
    if _is_port_open(HOST, PORT):
        print(f"[INFO] El Portal ISO 27001 ya se encuentra activo en {URL}")
        print("[INFO] Abriendo en el navegador predeterminado...")
        webbrowser.open(URL)
        time.sleep(3)
        return

    try:
        app = create_app("development")
        # Configuración optimizada para servidor local Waitress sobre HTTP
        app.config["DEBUG"] = False
        app.config["SESSION_COOKIE_SECURE"] = False

        os.makedirs(app.config["RESULTADOS_DIR"], exist_ok=True)

        print(f"[OK] Iniciando servidor local en: {URL}")
        print("[OK] Se abrirá automáticamente su navegador en unos segundos...")
        print()
        print("  - Capacitación Foundation : http://localhost:5013/capacitacion/foundation")
        print("  - Capacitación Auditor L. : http://localhost:5013/capacitacion/")
        print("  - Simulador de Examen     : http://localhost:5013/evaluacion/dashboard")
        print()
        print("  Mantenga esta ventana abierta mientras utiliza el portal.")
        print("  Presione CTRL+C o cierre esta ventana para detener el servidor.")
        print("=" * 72)

        threading.Thread(target=_open_browser_when_ready, daemon=True).start()

        serve(
            app,
            host=BIND_HOST,
            port=PORT,
            threads=6,
            url_scheme="http",
            ident="ISO27001Portal/2.0",
        )
    except KeyboardInterrupt:
        print("\n[INFO] Servidor detenido por el usuario.")
    except Exception as exc:
        print(f"\n[ERROR] No se pudo iniciar el Portal ISO 27001: {exc}")
        traceback.print_exc()
        print("\nVerifique que el servicio de PostgreSQL esté activo en localhost:5432.")
        try:
            input("\nPresione ENTER para cerrar...")
        except EOFError:
            pass
        sys.exit(1)


if __name__ == "__main__":
    main()
