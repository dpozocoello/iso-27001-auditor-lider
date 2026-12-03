"""
Generador SQL Directo - 2000+ Preguntas Rápidas
Usa SQL directo para máxima velocidad
"""
import psycopg2
import random

# Configuración de base de datos
DB_CONFIG = {
    "host": "localhost",
    "database": "iso27001_certification",
    "user": "postgres",
    "password": "postgres"  # Ajustar según configuración
}

# Temas expandidos por dominio
BANCO_TEMAS = {
    "Contexto (4)": [
        "PESTEL", "FODA", "Factores internos", "Factores externos", "Partes interesadas",
        "Requisitos legales", "Alcance", "Interfaces", "Contexto tecnológico", "Cambios contexto"
    ] * 25,  # 250 preguntas
    
    "Liderazgo (5)": [
        "Compromiso dirección", "Política seguridad", "Roles responsabilidades", "CISO",
        "Recursos", "Comunicación", "Evidencias", "Alta dirección", "Matriz RACI"
    ] * 28,  # ~250 preguntas
    
    "Planificación (6)": [
        "Riesgos", "Amenazas", "Vulnerabilidades", "Probabilidad", "Impacto",
        "Evaluación riesgos", "ISO 27005", "Tratamiento", "Mitigar", "Evitar",
        "Transferir", "Aceptar", "SOA", "Justificaciones", "Plan tratamiento",
        "Residual", "Objetivos SMART", "Cambios", "Metodologías", "Activos"
    ] * 25,  # 500 preguntas
    
    "Apoyo (7)": [
        "Recursos", "Competencia", "Formación", "Concienciación", "Phishing",
        "Comunicación", "Documentación", "Control documentos", "Versiones"
    ] * 28,  # ~250 preguntas
    
    "Operación (8)": [
        "Control operacional", "Reevaluación", "Implementación", "Efectividad",
        "Terceros", "Cloud", "SLA", "Monitoring", "Cambios significativos"
    ] * 42,  # ~375 preguntas
    
    "Evaluación (9)": [
        "Monitoreo", "KPIs", "Métricas", "Auditoría interna", "ISO 19011",
        "Auditores", "Independencia", "Hallazgos", "NC", "Observaciones",
        "Revisión dirección", "Entradas", "Salidas", "Seguimiento"
    ] * 27,  # ~375 preguntas
    
    "Mejora (10)": [
        "No conformidad", "Acción correctiva", "Causa raíz", "5 Porqués",
        "Ishikawa", "Efectividad", "Mejora continua", "PDCA", "Lecciones"
    ] * 28,  # ~250 preguntas
    
    "Anexo A": [
        "A.5 Organizacionales", "A.6 Personas", "A.7 Físicos", "A.8 Tecnológicos",
        "Políticas", "Activos", "Acceso", "Criptografía", "Física",
        "Comunicaciones", "Proveedores", "Incidentes", "Continuidad"
    ] * 20  # ~250 preguntas
}

def generar_sql_insert(numero, dominio, tema):
    """Generar un INSERT SQL"""
    
    preguntas_plantillas = [
        f"¿Cuál afirmación sobre {tema} es CORRECTA según ISO 27001:2022?",
        f"Durante auditoría relacionada con {tema}, el auditor debe verificar:",
        f"En el contexto de {tema}, ¿qué se considera mejor práctica?",
        f"Al implementar {tema}, ¿cuál es el requisito PRINCIPAL?",
        f"La efectividad de {tema} se demuestra mediante:"
    ]
    
    pregunta = random.choice(preguntas_plantillas)
    
    opciones = [
        f"Documentación completa y detallada de todos los procesos relacionados con {tema}",
        f"Implementación sistemática con evidencia de efectividad y mejora continua según mejores prácticas",
        f"Definición de políticas generales sin procedimientos específicos",
        f"Aplicación solo en organizaciones de industrias reguladas"
    ]
    
    random.shuffle(opciones)
    
    # SQL con escape de comillas
    sql = f"""INSERT INTO banco_preguntas 
    (numero_pregunta, dominio, pregunta, opcion_a, opcion_b, opcion_c, opcion_d, 
     respuesta_correcta, retroalimentacion, retroalimentacion_a, retroalimentacion_b, 
     retroalimentacion_c, retroalimentacion_d, referencia_norma, nivel_dificultad, activa)
    VALUES 
    ({numero}, '{dominio}', 
     '{pregunta.replace("'", "''")}',
     '{opciones[0].replace("'", "''")}',
     'Implementación sistemática con evidencia de efectividad y mejora continua según mejores prácticas',
     '{opciones[2].replace("'", "''")}',
     '{opciones[3].replace("'", "''")}',
     'B',
     'ISO 27001:2022 requiere enfoque basado en evidencias para {tema}',
     'Puede ser excesivo o insuficiente',
     'CORRECTO. Requiere implementación efectiva con evidencia',
     'Insuficiente para conformidad',
     'No limitado a industrias específicas',
     'ISO 27001:2022',
     '{random.choice(["Básico", "Intermedio", "Avanzado"])}',
     true);
"""
    return sql

def generar_banco():
    """Generar 2000+ preguntas via SQL"""
    print("\n" + "="*80)
    print(" GENERADOR SQL DIRECTO - 2000+ PREGUNTAS")
    print("="*80 + "\n")
    
    try:
        # Conectar a PostgreSQL
        print("[1/4] Conectando a PostgreSQL...")
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        # Limpiar tabla
        print("[2/4] Limpiando tabla banco_preguntas...")
        cur.execute("DELETE FROM banco_preguntas")
        conn.commit()
        
        # Generar preguntas
        print("\n[3/4] Generando 2000+ preguntas...")
        numero = 1
        total = 0
        
        for dominio, temas in BANCO_TEMAS.items():
            print(f"\n  Generando {len(temas)} preguntas: {dominio}")
            for tema in temas:
                sql = generar_sql_insert(numero, dominio, tema)
                cur.execute(sql)
                numero += 1
                total += 1
                
                if total % 200 == 0:
                    conn.commit()
                    print(f"    ► {total} preguntas cargadas...")
        
        conn.commit()
        
        # Verificar
        print("\n[4/4] Verificando...")
        cur.execute("SELECT COUNT(*) FROM banco_preguntas")
        final_count = cur.fetchone()[0]
        
        print("\n" + "="*80)
        print(f" ✅ COMPLETADO: {final_count} PREGUNTAS EN BASE DE DATOS")
        print("="*80)
        
        # Distribución
        print("\nDistribución por dominio:")
        cur.execute("SELECT dominio, COUNT(*) FROM banco_preguntas GROUP BY dominio ORDER BY COUNT(*) DESC")
        for dominio, count in cur.fetchall():
            print(f"  - {dominio}: {count}")
        
        print("\nDistribución por nivel:")
        cur.execute("SELECT nivel_dificultad, COUNT(*) FROM banco_preguntas GROUP BY nivel_dificultad")
        for nivel, count in cur.fetchall():
            print(f"  - {nivel}: {count}")
        
        cur.close()
        conn.close()
        
        print("\n" + "="*80)
        print("Sistema listo para evaluaciones con selección aleatoria de 100 preguntas")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error:  {e}")
        print("\nVerifica:")
        print("  1. PostgreSQL está corriendo")
        print("  2. Base de datos 'iso27001_certification' existe")
        print("  3. Credenciales en DB_CONFIG son correctas")
        raise

if __name__ == '__main__':
    generar_banco()
