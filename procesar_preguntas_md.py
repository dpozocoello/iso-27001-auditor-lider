
import re
import csv
import os

def parse_markdown_questions(md_path, output_csv):
    print(f"Procesando: {md_path}")
    
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Pattern to find each question block
    # Looks for **Pregunta X** ... until the next **Pregunta Y** or End of file
    # This is a simple state machine approach or regex split
    
    # Split by "**Pregunta" (assuming this pattern is consistent)
    # Note: We need to keep the content.
    
    # Let's try splitting by double newline + **Pregunta
    chunks = re.split(r'\n\n\*\*Pregunta', content)
    
    preguntas_extraidas = []
    
    # The first chunk might be header info, skip if it doesn't look like a question
    # But checking chunks[1:] effectively because split removes the delimiter
    
    # Actually, let's re-add the delimiter or just process carefully.
    
    # Better approach: Iterate lines to capture state
    
    questions = []
    current_q = {}
    state = "INIT" # INIT, QUESTION_TEXT, OPTIONS, ANSWER, FEEDBACK, REF
    
    lines = content.split('\n')
    
    current_text = []
    current_options = {}
    current_answer = ""
    current_feedback = []
    current_feedback_options = {} # Store specific feedback for A, B, C, D
    current_ref = ""
    current_domain = "General"
    
    # Regex for options A) ...
    opt_pattern = re.compile(r'^([A-D])\)\s+(.*)')
    
    # Regex for Answer
    ans_pattern = re.compile(r'\*\*Respuesta Correcta:\*\*\s*([A-D])')
    
    # Regex for Domain
    domain_pattern = re.compile(r'### DOMINIO:\s+(.*)')
    
    question_counter = 0

    for line in lines:
        line = line.strip()
        
        # Detect Domain
        if "### DOMINIO:" in line:
            match = domain_pattern.search(line)
            if match:
                current_domain = match.group(1).strip()
            continue

        # Detect Start of Question
        if line.startswith("**Pregunta"):
            # Save previous question if exists
            if current_q:
                # Save processed data
                questions.append({
                    "dominio": current_domain,
                    "pregunta": "\n".join(current_text).strip(),
                    "opcion_a": current_options.get('A', ''),
                    "opcion_b": current_options.get('B', ''),
                    "opcion_c": current_options.get('C', ''),
                    "opcion_d": current_options.get('D', ''),
                    "respuesta_correcta": current_answer,
                    "retroalimentacion": "\n".join(current_feedback).strip(),
                    "retroalimentacion_a": current_feedback_options.get('A', ''),
                    "retroalimentacion_b": current_feedback_options.get('B', ''),
                    "retroalimentacion_c": current_feedback_options.get('C', ''),
                    "retroalimentacion_d": current_feedback_options.get('D', ''),
                    "referencia": current_ref,
                    "nivel": "Intermedio" # Default
                })
            
            # Reset
            current_q = True
            current_text = []
            current_options = {}
            current_answer = ""
            current_feedback = []
            current_feedback_options = {}
            current_ref = ""
            state = "QUESTION_TEXT"
            question_counter += 1
            continue
            
        if not current_q:
            continue
            
        # Parse based on state implied by content
        
        # Check for Options
        opt_match = opt_pattern.match(line)
        if opt_match:
            state = "OPTIONS"
            current_options[opt_match.group(1)] = opt_match.group(2)
            continue
            
        # Check for Answer
        ans_match = ans_pattern.match(line)
        if ans_match:
            state = "ANSWER"
            current_answer = ans_match.group(1)
            continue
            
        # Check for Feedback Header
        if "**Retroalimentación:**" in line:
            state = "FEEDBACK"
            continue
            
        # Check for specific feedback lines like "- **Opción A (Correcta)**: ..."
        # or "- **Opción B**: ..."
        if state == "FEEDBACK" and line.startswith("- **Opción"):
            # Extract which option
            # e.g. "- **Opción B (Correcta)**: ..."
            # e.g. "- **Opción A**: ..."
            
            opt_fb_match = re.search(r'\*\*Opción\s+([A-D])', line)
            if opt_fb_match:
                opt_letter = opt_fb_match.group(1)
                # Clean the text
                # Remove "- **Opción X...**: "
                clean_fb = re.sub(r'-\s+\*\*Opción\s+[A-D].*?\*\*:\s*', '', line)
                current_feedback_options[opt_letter] = clean_fb
            
            # Also append to general feedback for context
            current_feedback.append(line)
            continue

        # Check for Reference
        if "**Referencia normativa:**" in line:
            state = "REF"
            current_ref = line.replace("**Referencia normativa:**", "").strip()
            continue
            
        # General text accumulation based on mostly previous state
        if state == "QUESTION_TEXT":
            if line and not line.startswith("---"):
                current_text.append(line)
        elif state == "FEEDBACK":
            if line and not line.startswith("---") and not line.startswith("**Referencia"):
                current_feedback.append(line)

    # Add last question
    if current_q:
        questions.append({
            "dominio": current_domain,
            "pregunta": "\n".join(current_text).strip(),
            "opcion_a": current_options.get('A', ''),
            "opcion_b": current_options.get('B', ''),
            "opcion_c": current_options.get('C', ''),
            "opcion_d": current_options.get('D', ''),
            "respuesta_correcta": current_answer,
            "retroalimentacion": "\n".join(current_feedback).strip(),
            "retroalimentacion_a": current_feedback_options.get('A', ''),
            "retroalimentacion_b": current_feedback_options.get('B', ''),
            "retroalimentacion_c": current_feedback_options.get('C', ''),
            "retroalimentacion_d": current_feedback_options.get('D', ''),
            "referencia": current_ref,
            "nivel": "Intermedio"
        })

    print(f"Total preguntas extraídas: {len(questions)}")
    
    # Write to CSV
    with open(output_csv, 'w', newline='', encoding='utf-8-sig') as csvfile:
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
        
        for i, q in enumerate(questions, 1):
            writer.writerow({
                'numero_pregunta': i + 5000, # Start high to identify them vs synthetic
                'dominio': q['dominio'],
                'pregunta': q['pregunta'],
                'opcion_a': q['opcion_a'],
                'opcion_b': q['opcion_b'],
                'opcion_c': q['opcion_c'],
                'opcion_d': q['opcion_d'],
                'respuesta_correcta': q['respuesta_correcta'],
                'retroalimentacion': q['retroalimentacion'],
                'retroalimentacion_a': q['retroalimentacion_a'],
                'retroalimentacion_b': q['retroalimentacion_b'],
                'retroalimentacion_c': q['retroalimentacion_c'],
                'retroalimentacion_d': q['retroalimentacion_d'],
                'referencia_norma': q['referencia'],
                'nivel_dificultad': q['nivel'],
                'activa': True
            })

    print(f"CSV generado: {output_csv}")

if __name__ == "__main__":
    parse_markdown_questions(
        r"C:\applications\ISO-27001-auditor-lider\Banco_Preguntas_ISO27001.md",
        r"C:\applications\ISO-27001-auditor-lider\preguntas_importadas_md.csv"
    )
