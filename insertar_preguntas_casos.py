"""
Script para insertar preguntas basadas en Casos de Estudio Reales
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import BancoPregunta

def insertar_casos():
    print("\n" + "="*80)
    print(" INSERTANDO PREGUNTAS DE CASOS DE ESTUDIO")
    print("="*80 + "\n")
    
    app = create_app('development')
    
    preguntas_casos = [
        # CASO 1: FinTech Solutions (ExpansiÃ³n GeogrÃ¡fica)
        {
            "dominio": "Contexto de la OrganizaciÃ³n (ClÃ¡usula 4)",
            "pregunta": "CASO FINTECH: Una empresa certificada ISO 27001 en Madrid abre oficinas en MÃ©xico y Singapur. Â¿Cubre el alcance actual de 'servicios en Madrid' las nuevas oficinas?",
            "opcion_a": "SÃ­, la certificaciÃ³n es global para la organizaciÃ³n",
            "opcion_b": "SÃ­, si los procesos son idÃ©nticos",
            "opcion_c": "No, el alcance geogrÃ¡fico estÃ¡ limitado a Madrid y debe actualizarse",
            "opcion_d": "Depende del tamaÃ±o de las nuevas oficinas",
            "respuesta_correcta": "C",
            "retroalimentacion": "El alcance debe definirse claramente incluyendo lÃ­mites fÃ­sicos. Si el alcance actual especifica 'Madrid', las nuevas ubicaciones estÃ¡n fuera hasta que se actualice el alcance (ClÃ¡usula 4.3).",
            "referencia_norma": "ISO 27001:2022, 4.3",
            "nivel_dificultad": "Intermedio"
        },
        {
            "dominio": "PlanificaciÃ³n (ClÃ¡usula 6)",
            "pregunta": "CASO FINTECH: Al expandirse a nuevos paÃ­ses con leyes diferentes (GDPR vs leyes locales), Â¿quÃ© debe hacer la organizaciÃ³n prioritariamente?",
            "opcion_a": "Aplicar GDPR en todas partes por ser mÃ¡s estricto",
            "opcion_b": "Ignorar leyes locales y seguir polÃ­ticas corporativas",
            "opcion_c": "Identificar requisitos legales de cada nueva jurisdicciÃ³n (4.2) y reevaluar riesgos de cumplimiento",
            "opcion_d": "Contratar abogados locales antes de implementar controles tÃ©cnicos",
            "respuesta_correcta": "C",
            "retroalimentacion": "La ClÃ¡usula 4.2 requiere determinar los requisitos de partes interesadas, incluyendo autoridades legales y regulatorias de cada jurisdicciÃ³n.",
            "referencia_norma": "ISO 27001:2022, 4.2",
            "nivel_dificultad": "Avanzado"
        },
        
        # CASO 2: Hospital (Ransomware)
        {
            "dominio": "GestiÃ³n de Incidentes",
            "pregunta": "CASO HOSPITAL: Un hospital certificado sufre un ataque de ransomware que paraliza sistemas por 48h. Â¿Significa esto que su SGSI no es efectivo y perderÃ¡n la certificaciÃ³n?",
            "opcion_a": "SÃ­, una interrupciÃ³n de 48h es inaceptable para ISO 27001",
            "opcion_b": "SÃ­, porque el ransomware pasÃ³ los controles antivirus",
            "opcion_c": "No necesariamente. Si gestionaron el incidente segÃºn su plan, recuperaron operaciones y mejoraron el sistema, el SGSI funcionÃ³",
            "opcion_d": "No, porque los hospitales tienen exenciones especiales",
            "respuesta_correcta": "C",
            "retroalimentacion": "ISO 27001 no garantiza inmunidad. La efectividad se demuestra en la capacidad de reacciÃ³n, gestiÃ³n del incidente, recuperaciÃ³n y aprendizaje (Mejora Continua).",
            "referencia_norma": "ISO 27001:2022, ClÃ¡usula 10",
            "nivel_dificultad": "Avanzado"
        },
        {
            "dominio": "OperaciÃ³n (ClÃ¡usula 8)",
            "pregunta": "CASO HOSPITAL: El ataque entrÃ³ por un email de phishing abierto por un empleado. Â¿QuÃ© 'No Conformidad' es mÃ¡s probable que levante el auditor?",
            "opcion_a": "Falla en los firewalls (A.8.22)",
            "opcion_b": "Falta de ConcienciaciÃ³n y formaciÃ³n efectiva (7.3)",
            "opcion_c": "Inexistencia de polÃ­tica de contraseÃ±as (A.5.17)",
            "opcion_d": "Falta de cifrado de datos (A.8.24)",
            "respuesta_correcta": "B",
            "retroalimentacion": "El factor humano es el eslabÃ³n mÃ¡s dÃ©bil. Si un empleado cae en phishing, evidencia una debilidad en la concienciaciÃ³n (ClÃ¡usula 7.3), que es un requisito del SGSI.",
            "referencia_norma": "ISO 27001:2022, 7.3",
            "nivel_dificultad": "Intermedio"
        },

        # CASO 3: Retailer (MigraciÃ³n a AWS)
        {
            "dominio": "Relaciones con Proveedores (A.5)",
            "pregunta": "CASO RETAILER: Una empresa migra sus servidores a AWS. El CIO dice que pueden eliminar los controles de seguridad fÃ­sica de su SOA. Â¿Es correcto?",
            "opcion_a": "SÃ­, AWS se encarga de todo",
            "opcion_b": "No, ahora deben incluir controles fÃ­sicos de sus propias oficinas de acceso y verificar los de AWS mediante auditorÃ­as/certificaciones",
            "opcion_c": "SÃ­, la nube no tiene ubicaciÃ³n fÃ­sica relevante",
            "opcion_d": "No, deben ir a auditar fÃ­sicamente los datacenters de AWS",
            "respuesta_correcta": "B",
            "retroalimentacion": "No se pueden eliminar controles, cambia su implementaciÃ³n. La organizaciÃ³n aÃºn debe proteger sus puntos de acceso (oficinas) y gestionar al proveedor (A.5.19, A.5.23) verificando que Ã©l cumpla su parte.",
            "referencia_norma": "ISO 27001:2022, A.5.23",
            "nivel_dificultad": "Avanzado"
        },
        {
            "dominio": "Seguridad en la Nube",
            "pregunta": "CASO RETAILER: En el modelo de responsabilidad compartida con AWS, Â¿quiÃ©n es responsable de la gestiÃ³n de parches del Sistema Operativo de una instancia EC2?",
            "opcion_a": "AWS siempre",
            "opcion_b": "AWS si se paga soporte premium",
            "opcion_c": "El cliente (la organizaciÃ³n)",
            "opcion_d": "Es automÃ¡tico",
            "respuesta_correcta": "C",
            "retroalimentacion": "En IaaS (Infrastructure as a Service), el cliente es responsable del sistema operativo 'para arriba', incluyendo parches, datos y aplicaciones. AWS cuida el hardware y la infraestructura 'para abajo'.",
            "referencia_norma": "ISO 27001:2022, A.5.23",
            "nivel_dificultad": "Experto"
        }
    ]

    with app.app_context():
        # Obtener max numero
        max_numero = db.session.query(db.func.max(BancoPregunta.numero_pregunta)).scalar() or 0
        cargadas = 0
        
        print(f"[INFO] Insertando {len(preguntas_casos)} preguntas de casos de estudio...")
        
        for i, p_data in enumerate(preguntas_casos):
            try:
                # Valores por defecto para campos no especificados
                pregunta = BancoPregunta(
                    numero_pregunta=max_numero + i + 1,
                    dominio=p_data['dominio'],
                    pregunta=p_data['pregunta'],
                    opcion_a=p_data['opcion_a'],
                    opcion_b=p_data['opcion_b'],
                    opcion_c=p_data['opcion_c'],
                    opcion_d=p_data['opcion_d'],
                    respuesta_correcta=p_data['respuesta_correcta'],
                    retroalimentacion=p_data['retroalimentacion'],
                    retroalimentacion_a="Ver retroalimentación general",
                    retroalimentacion_b="Ver retroalimentación general",
                    retroalimentacion_c="Ver retroalimentación general",
                    retroalimentacion_d="Ver retroalimentación general",
                    referencia_norma=p_data['referencia_norma'],
                    nivel_dificultad=p_data['nivel_dificultad'],
                    activa=True
                )
                db.session.add(pregunta)
                cargadas += 1
            except Exception as e:
                print(f"Error en pregunta {i}: {e}")
        
        db.session.commit()
        
        final_count = BancoPregunta.query.count()
        print(f"\n  OK {cargadas} preguntas de casos aÃ±adidas.")
        print(f"  TOTAL FINAL EN BASE DE DATOS: {final_count}")
        print("\n" + "="*80 + "\n")

if __name__ == '__main__':
    try:
        insertar_casos()
    except Exception as e:
        print(f"Error: {e}")
