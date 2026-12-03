import csv
import json
import os
import sys

# Definir rutas
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, 'mobile_questions.json')

# Lista de archivos CSV a procesar (en orden de prioridad/novedad)
CSV_FILES = [
    'banco_3000_preguntas_20260120_201644.csv',
    'preguntas_importadas_md.csv'
]

def export_questions():
    all_questions = []
    seen_questions = set()

    print("Iniciando exportación de preguntas para móvil...")

    for csv_file in CSV_FILES:
        csv_path = os.path.join(BASE_DIR, csv_file)
        if not os.path.exists(csv_path):
            print(f"Advertencia: Archivo {csv_file} no encontrado.")
            continue
            
        print(f"Procesando {csv_file}...")
        
        try:
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                count = 0
                for row in reader:
                    # Limpiar y normalizar datos
                    pregunta_texto = row.get('pregunta', '').strip()
                    
                    if not pregunta_texto or pregunta_texto in seen_questions:
                        continue
                        
                    seen_questions.add(pregunta_texto)
                    
                    # Estructura para la app móvil
                    question_obj = {
                        'id': len(all_questions) + 1,
                        'domain': row.get('dominio', 'General'),
                        'question': pregunta_texto,
                        'options': [
                            row.get('opcion_a', ''),
                            row.get('opcion_b', ''),
                            row.get('opcion_c', ''),
                            row.get('opcion_d', '')
                        ],
                        'correct_answer_index': 0, # Placeholder, set below
                        'explanation': row.get('explicacion', '')
                    }
                    
                    # Calculate correct index safely
                    ans_char = row.get('respuesta_correcta', 'a').lower().strip()
                    mapping = {'a': 0, 'b': 1, 'c': 2, 'd': 3}
                    question_obj['correct_answer_index'] = mapping.get(ans_char, 0)

                    all_questions.append(question_obj)
                    count += 1
                print(f"  - Importadas {count} preguntas nuevas.")
                
        except Exception as e:
            print(f"Error leyendo {csv_file}: {e}")

    # Guardar JSON
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)

    print(f"Exportación completada. Total preguntas: {len(all_questions)}")
    print(f"Archivo generado: {OUTPUT_FILE}")

if __name__ == '__main__':
    export_questions()
