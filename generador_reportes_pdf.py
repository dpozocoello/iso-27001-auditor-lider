"""
===========================================================
Script: generador_reportes_pdf.py
Purpose: PDF Report Generator for ISO 27001 Certification Evaluations
Version: 1.0
Date: 2026-01-20
===========================================================

This script connects to PostgreSQL database and generates detailed PDF reports
for ISO 27001:2022 certification evaluations.

Dependencies:
    - psycopg2-binary: PostgreSQL database adapter
    - fpdf2: PDF generation library

Usage:
    python generador_reportes_pdf.py --evaluacion_id 1
    python generador_reportes_pdf.py --usuario_email diego.pozo@ejemplo.com

"""

import os
import sys
import argparse
import re
from datetime import datetime
from typing import Dict, List, Tuple
import psycopg2
from psycopg2 import sql
from psycopg2.extras import RealDictCursor
from fpdf import FPDF

# ===========================================================
# CONFIGURATION
# ===========================================================

DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'iso27001_certification',
    'user': 'postgres',
    'password': 'postgres'
}

RESULTADOS_DIR = r'd:\Users\javier.pozo\Documents\Ducumentos_PostgreSQL\scripts\ISO-27001-auditor-lider\resultados'

# Colores en RGB
COLOR_CORRECTO = (46, 125, 50)      # Verde
COLOR_INCORRECTO = (198, 40, 40)    # Rojo
COLOR_ENCABEZADO = (13, 71, 161)     # Azul
COLOR_FEEDBACK = (245, 245, 245)     # Gris claro para fondo

# ===========================================================
# DATABASE CONNECTION
# ===========================================================

class DatabaseConnection:
    """Manages PostgreSQL database connection"""
    
    def __init__(self, config: Dict[str, str]):
        self.config = config
        self.connection = None
    
    def __enter__(self):
        """Context manager entry"""
        try:
            self.connection = psycopg2.connect(**self.config)
            return self.connection
        except psycopg2.Error as e:
            print(f"Error conectando a la base de datos: {e}")
            sys.exit(1)
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        if self.connection:
            self.connection.close()

# ===========================================================
# PDF GENERATION
# ===========================================================

class ISO27001ReportPDF(FPDF):
    """Custom PDF class for ISO 27001 evaluation reports"""
    
    def __init__(self, usuario_nombre: str, fecha_evaluacion: str):
        super().__init__()
        self.usuario_nombre = usuario_nombre
        self.fecha_evaluacion = fecha_evaluacion
        self.set_auto_page_break(auto=True, margin=15)
        self.add_page()
    
    def header(self):
        """PDF header with ISO 27001 branding"""
        # Logo/Title area
        self.set_font('Arial', 'B', 16)
        self.set_text_color(*COLOR_ENCABEZADO)
        self.cell(0, 10, 'Reporte de Evaluación ISO 27001:2022', 0, 1, 'C')
        self.set_font('Arial', 'B', 12)
        self.cell(0, 8, 'Lead Auditor Certification Exam', 0, 1, 'C')
        
        # Line separator
        self.set_draw_color(*COLOR_ENCABEZADO)
        self.set_line_width(0.5)
        self.line(10, 30, 200, 30)
        self.ln(5)
    
    def footer(self):
        """PDF footer with page number"""
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Página {self.page_no()}/{{nb}}', 0, 0, 'C')
    
    def add_evaluation_header(self, datos_evaluacion: Dict):
        """Add evaluation summary header"""
        self.set_font('Arial', 'B', 14)
        self.set_text_color(0, 0, 0)
        self.cell(0, 10, 'Información de la Evaluación', 0, 1, 'L')
        self.ln(2)
        
        # User information
        self.set_font('Arial', '', 11)
        self.cell(50, 8, 'Evaluado:', 0, 0)
        self.set_font('Arial', 'B', 11)
        self.cell(0, 8, datos_evaluacion['nombre_completo'], 0, 1)
        
        self.set_font('Arial', '', 11)
        self.cell(50, 8, 'Email:', 0, 0)
        self.set_font('Arial', 'B', 11)
        self.cell(0, 8, datos_evaluacion['email'], 0, 1)
        
        if datos_evaluacion.get('organizacion'):
            self.set_font('Arial', '', 11)
            self.cell(50, 8, 'Organización:', 0, 0)
            self.set_font('Arial', 'B', 11)
            self.cell(0, 8, datos_evaluacion['organizacion'], 0, 1)
        
        self.set_font('Arial', '', 11)
        self.cell(50, 8, 'Fecha:', 0, 0)
        self.set_font('Arial', 'B', 11)
        self.cell(0, 8, datos_evaluacion['fecha_evaluacion'].strftime('%d/%m/%Y %H:%M'), 0, 1)
        
        if datos_evaluacion.get('duracion_minutos'):
            self.set_font('Arial', '', 11)
            self.cell(50, 8, 'Duración:', 0, 0)
            self.set_font('Arial', 'B', 11)
            self.cell(0, 8, f"{datos_evaluacion['duracion_minutos']} minutos", 0, 1)
        
        self.ln(5)
    
    def add_results_summary(self, datos_evaluacion: Dict, stats_by_domain: List[Dict]):
        """Add results summary section"""
        # Results box
        self.set_fill_color(240, 240, 240)
        self.set_draw_color(200, 200, 200)
        self.rect(10, self.get_y(), 190, 35, 'FD')
        
        y_start = self.get_y() + 5
        
        # Score
        self.set_xy(15, y_start)
        self.set_font('Arial', 'B', 14)
        self.cell(0, 8, 'Resultado Final', 0, 1)
        
        self.set_xy(15, y_start + 10)
        self.set_font('Arial', '', 11)
        self.cell(90, 7, f"Preguntas Correctas: {datos_evaluacion['preguntas_correctas']} / {datos_evaluacion['preguntas_totales']}", 0, 0)
        self.cell(90, 7, f"Porcentaje: {datos_evaluacion['porcentaje']:.2f}%", 0, 1)
        
        # Status with color
        self.set_xy(15, y_start + 20)
        self.set_font('Arial', 'B', 12)
        if datos_evaluacion['aprobado']:
            self.set_text_color(*COLOR_CORRECTO)
            status_text = f"ESTADO: APROBADO ✓"
        else:
            self.set_text_color(*COLOR_INCORRECTO)
            status_text = f"ESTADO: REPROBADO ✗"
        self.cell(0, 7, status_text, 0, 1)
        
        self.set_text_color(0, 0, 0)
        self.set_y(self.get_y() + 10)
        
        # Statistics by domain
        if stats_by_domain:
            self.set_font('Arial', 'B', 12)
            self.cell(0, 8, 'Rendimiento por Dominio ISO 27001:2022', 0, 1)
            self.ln(2)
            
            # Table header
            self.set_fill_color(220, 220, 220)
            self.set_font('Arial', 'B', 10)
            self.cell(110, 7, 'Dominio', 1, 0, 'L', True)
            self.cell(30, 7, 'Correctas', 1, 0, 'C', True)
            self.cell(25, 7, 'Total', 1, 0, 'C', True)
            self.cell(25, 7, '%', 1, 1, 'C', True)
            
            # Table rows
            self.set_font('Arial', '', 9)
            for stat in stats_by_domain:
                self.cell(110, 6, stat['dominio'][:45], 1, 0, 'L')
                self.cell(30, 6, str(stat['correctas']), 1, 0, 'C')
                self.cell(25, 6, str(stat['total_preguntas']), 1, 0, 'C')
                pct_cell = f"{stat['porcentaje']:.1f}%"
                self.cell(25, 6, pct_cell, 1, 1, 'C')
        
        self.ln(5)
    
    def add_question_detail(self, num: int, pregunta: Dict):
        """Add detailed question with answer and feedback"""
        # Check if we need a new page
        if self.get_y() > 250:
            self.add_page()
        
        # Question number and domain
        self.set_font('Arial', 'B', 11)
        self.set_text_color(*COLOR_ENCABEZADO)
        self.cell(0, 7, f"Pregunta {num} - {pregunta['dominio']}", 0, 1)
        
        # Question text
        self.set_font('Arial', '', 10)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 5, pregunta['pregunta'])
        self.ln(2)
        
        # Options
        opciones = ['A', 'B', 'C', 'D']
        for opc in opciones:
            texto_opcion = pregunta[f'opcion_{opc.lower()}']
            self.set_font('Arial', 'B', 10)
            self.cell(10, 5, f"{opc})", 0, 0)
            self.set_font('Arial', '', 10)
            self.multi_cell(0, 5, texto_opcion)
        
        self.ln(2)
        
        # User answer vs correct answer
        respuesta_usuario = pregunta['respuesta_usuario']
        respuesta_correcta = pregunta['respuesta_correcta']
        es_correcta = pregunta['es_correcta']
        
        # Answer status box
        if es_correcta:
            self.set_fill_color(*COLOR_CORRECTO)
            self.set_text_color(255, 255, 255)
            icono = '✓'
            texto = f"CORRECTA {icono}"
        else:
            self.set_fill_color(*COLOR_INCORRECTO)
            self.set_text_color(255, 255, 255)
            icono = '✗'
            texto = f"INCORRECTA {icono}"
        
        self.set_font('Arial', 'B', 10)
        self.cell(50, 7, texto, 1, 0, 'C', True)
        
        self.set_text_color(0, 0, 0)
        self.set_fill_color(255, 255, 255)
        self.set_font('Arial', '', 10)
        self.cell(70, 7, f"Tu respuesta: {respuesta_usuario}", 1, 0, 'L')
        self.cell(70, 7, f"Correcta: {respuesta_correcta}", 1, 1, 'L')
        
        self.ln(2)
        
        # Feedback
        self.set_fill_color(*COLOR_FEEDBACK)
        self.set_font('Arial', 'B', 10)
        self.cell(0, 6, 'Retroalimentación Técnica:', 0, 1, 'L', True)
        
        # Feedback for correct answer
        self.set_font('Arial', '', 9)
        retro_correcta = pregunta[f'retroalimentacion_{respuesta_correcta.lower()}']
        if retro_correcta:
            self.set_font('Arial', 'B', 9)
            self.cell(0, 5, f'Opción {respuesta_correcta} (Correcta):', 0, 1)
            self.set_font('Arial', '', 9)
            self.multi_cell(0, 4, retro_correcta)
        
        # Feedback for user's answer if incorrect
        if not es_correcta and respuesta_usuario:
            retro_usuario = pregunta[f'retroalimentacion_{respuesta_usuario.lower()}']
            if retro_usuario:
                self.ln(1)
                self.set_font('Arial', 'B', 9)
                self.cell(0, 5, f'Opción {respuesta_usuario} (Tu respuesta - Incorrecta):', 0, 1)
                self.set_font('Arial', '', 9)
                self.multi_cell(0, 4, retro_usuario)
        
        # Reference
        if pregunta.get('referencia_norma'):
            self.ln(1)
            self.set_font('Arial', 'I', 8)
            self.set_text_color(100, 100, 100)
            self.cell(0, 5, f"Referencia: {pregunta['referencia_norma']}", 0, 1)
        
        # Separator line
        self.set_text_color(0, 0, 0)
        self.set_draw_color(200, 200, 200)
        self.line(10, self.get_y() + 2, 200, self.get_y() + 2)
        self.ln(5)

# ===========================================================
# DATA RETRIEVAL
# ===========================================================

def get_evaluacion_data(conn, evaluacion_id: int) -> Tuple[Dict, List[Dict], List[Dict]]:
    """Retrieve evaluation data from database"""
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    # Get evaluation summary
    cursor.execute("""
        SELECT 
            e.id_evaluacion,
            u.nombre_completo,
            u.email,
            u.organizacion,
            e.fecha_evaluacion,
            e.fecha_finalizacion,
            e.preguntas_correctas,
            e.preguntas_incorrectas,
            e.preguntas_totales,
            e.porcentaje,
            e.aprobado,
            e.duracion_minutos,
            e.estado
        FROM evaluaciones e
        INNER JOIN usuarios u ON e.id_usuario = u.id_usuario
        WHERE e.id_evaluacion = %s
    """, (evaluacion_id,))
    
    evaluacion = cursor.fetchone()
    if not evaluacion:
        raise ValueError(f"No se encontró la evaluación con ID {evaluacion_id}")
    
    # Get statistics by domain
    cursor.execute("SELECT * FROM estadisticas_por_dominio(%s)", (evaluacion_id,))
    stats = cursor.fetchall()
    
    # Get question details
    cursor.execute("SELECT * FROM obtener_detalle_evaluacion_completo(%s)", (evaluacion_id,))
    preguntas = cursor.fetchall()
    
    cursor.close()
    
    return dict(evaluacion), [dict(s) for s in stats], [dict(p) for p in preguntas]

def get_latest_evaluacion_by_email(conn, email: str) -> int:
    """Get the latest evaluation ID for a user by email"""
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.id_evaluacion
        FROM evaluaciones e
        INNER JOIN usuarios u ON e.id_usuario = u.id_usuario
        WHERE u.email = %s
        ORDER BY e.fecha_evaluacion DESC
        LIMIT 1
    """, (email,))
    
    result = cursor.fetchone()
    cursor.close()
    
    if not result:
        raise ValueError(f"No se encontraron evaluaciones para el email {email}")
    
    return result[0]

# ===========================================================
# PDF GENERATION
# ===========================================================

def sanitize_filename(nombre: str) -> str:
    """Sanitize filename removing special characters"""
    # Remove special characters and replace spaces with underscores
    nombre = re.sub(r'[^\w\s-]', '', nombre)
    nombre = re.sub(r'[\s]+', '_', nombre)
    return nombre

def generate_pdf_report(evaluacion_data: Dict, stats_by_domain: List[Dict], preguntas: List[Dict]) -> str:
    """Generate PDF report and return filepath"""
    
    # Create resultados directory if it doesn't exist
    os.makedirs(RESULTADOS_DIR, exist_ok=True)
    
    # Generate filename
    nombre_usuario = sanitize_filename(evaluacion_data['nombre_completo'])
    fecha_str = evaluacion_data['fecha_evaluacion'].strftime('%Y%m%d')
    filename = f"Resultado_ISO27001_{nombre_usuario}_{fecha_str}.pdf"
    filepath = os.path.join(RESULTADOS_DIR, filename)
    
    # Create PDF
    pdf = ISO27001ReportPDF(
        usuario_nombre=evaluacion_data['nombre_completo'],
        fecha_evaluacion=evaluacion_data['fecha_evaluacion'].strftime('%d/%m/%Y')
    )
    
    # Add header and summary
    pdf.add_evaluation_header(evaluacion_data)
    pdf.add_results_summary(evaluacion_data, stats_by_domain)
    
    # Add page break before questions
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Detalle de Preguntas y Retroalimentación', 0, 1, 'C')
    pdf.ln(5)
    
    # Add all questions
    for i, pregunta in enumerate(preguntas, 1):
        pdf.add_question_detail(i, pregunta)
    
    # Save PDF
    pdf.output(filepath)
    
    return filepath

# ===========================================================
# MAIN FUNCTION
# ===========================================================

def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(
        description='Generador de Reportes PDF para Evaluaciones ISO 27001:2022'
    )
    parser.add_argument('--evaluacion_id', type=int, help='ID de la evaluación')
    parser.add_argument('--usuario_email', type=str, help='Email del usuario (usa la evaluación más reciente)')
    
    args = parser.parse_args()
    
    if not args.evaluacion_id and not args.usuario_email:
        parser.error('Debe proporcionar --evaluacion_id o --usuario_email')
    
    try:
        # Connect to database
        with DatabaseConnection(DB_CONFIG) as conn:
            # Get evaluation ID
            if args.usuario_email:
                evaluacion_id = get_latest_evaluacion_by_email(conn, args.usuario_email)
                print(f"Encontrada evaluación ID {evaluacion_id} para {args.usuario_email}")
            else:
                evaluacion_id = args.evaluacion_id
            
            # Retrieve data
            print(f"Obteniendo datos de la evaluación {evaluacion_id}...")
            evaluacion_data, stats, preguntas = get_evaluacion_data(conn, evaluacion_id)
            
            # Generate PDF
            print("Generando reporte PDF...")
            filepath = generate_pdf_report(evaluacion_data, stats, preguntas)
            
            print(f"\n{'='*60}")
            print(f"✓ Reporte PDF generado exitosamente")
            print(f"{'='*60}")
            print(f"Usuario: {evaluacion_data['nombre_completo']}")
            print(f"Fecha: {evaluacion_data['fecha_evaluacion'].strftime('%d/%m/%Y %H:%M')}")
            print(f"Resultado: {'APROBADO ✓' if evaluacion_data['aprobado'] else 'REPROBADO ✗'}")
            print(f"Porcentaje: {evaluacion_data['porcentaje']:.2f}%")
            print(f"\nArchivo: {filepath}")
            print(f"{'='*60}\n")
            
    except Exception as e:
        print(f"\n✗ Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
