import os
import fitz  # PyMuPDF
import docx
import shutil

INPUT_DIR = r"c:\applications\ISO-27001-auditor-lider_v1.3\27001\27001"
# The path might actually be 1.2 since I only modified contents
INPUT_DIR = r"c:\applications\ISO-27001-auditor-lider_v1.2\27001\27001"

OUTPUT_DIR = r"c:\applications\ISO-27001-auditor-lider_v1.2\app\static\capacitacion"

def ensure_dir(d):
    if not os.path.exists(d):
        os.makedirs(d)

def process_pdf(file_path, out_file):
    print(f"Procesando PDF (Layout Limpio): {file_path}")
    
    # Check if it's likely a presentation (Day 1, Day 2, etc, or landscape)
    is_presentation = "Day " in file_path or "Case " in file_path or "Worksheet" in file_path
    
    try:
        doc = fitz.open(file_path)
        with open(out_file, 'w', encoding='utf-8') as f:
            f.write('<div class="pdf-content">\n')
            
            for i, page in enumerate(doc):
                # Usar get_text("blocks") y generar nosotros el HTML, evitando posiciones absolutas
                f.write(f'<div class="pdf-page text-start" id="page-{i+1}" style="border: 1px solid #e0e0e0; margin-bottom: 30px; padding: 40px; border-radius: 8px; background: white; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">\n')
                f.write(f'<h6 class="text-muted text-end border-bottom pb-2 mb-4">Página {i+1} / {len(doc)}</h6>\n')
                
                blocks = page.get_text("blocks")
                # blocks is a list of tuples: (x0, y0, x1, y1, "text", block_no, block_type)
                # block_type 0 = texto, 1 = imagen
                
                # Sort blocks vertically, then horizontally to read naturally
                blocks.sort(key=lambda b: (b[1], b[0]))
                
                for b in blocks:
                    if b[6] == 0: # Texto
                        text = b[4].strip()
                        if not text:
                            continue
                            
                        # Pequeña heurística para títulos vs párrafos
                        if len(text) < 100 and text.isupper():
                             f.write(f'<h4 class="text-primary mt-3 mb-2">{text}</h4>\n')
                        elif len(text) < 60 and not text.endswith('.') and not text.endswith(':'):
                             f.write(f'<h5 class="text-dark mt-2 mb-2 font-weight-bold">{text}</h5>\n')
                        else:
                             # Convert newlines to breaks where appropriate, or join if it seems like a wrapped paragraph
                             clean_text = text.replace('\\n', ' ').replace('\n', '<br>')
                             f.write(f'<p class="mb-3 lead" style="font-size: 1.1rem; line-height: 1.6;">{clean_text}</p>\n')
                    elif b[6] == 1:
                        # Imagen (Lo omitimos como src directo web para simplificar, o pondríamos placeholder)
                        f.write(f'<div class="text-center my-3 p-3 bg-light rounded text-muted"><i class="fas fa-image fa-2x"></i><br><small>[Diagrama o Gráfico en el PDF original]</small></div>\n')
                        
                f.write('</div>\n')
            f.write('</div>\n')
        doc.close()
    except Exception as e:
        print(f"Error procesando {file_path}: {e}")

def process_docx(file_path, out_file):
    print(f"Procesando DOCX: {file_path}")
    try:
        doc = docx.Document(file_path)
        with open(out_file, 'w', encoding='utf-8') as f:
            f.write('<div class="docx-content">\n')
            for para in doc.paragraphs:
                if para.text.strip():
                    # Check style roughly
                    if para.style.name.startswith('Heading 1'):
                        f.write(f'<h1>{para.text}</h1>\n')
                    elif para.style.name.startswith('Heading 2'):
                        f.write(f'<h2>{para.text}</h2>\n')
                    else:
                        f.write(f'<p>{para.text}</p>\n')
            f.write('</div>\n')
    except Exception as e:
        print(f"Error procesando {file_path}: {e}")

def main():
    ensure_dir(OUTPUT_DIR)
    
    if not os.path.exists(INPUT_DIR):
        print(f"Directorio de entrada no encontrado: {INPUT_DIR}")
        return

    for filename in os.listdir(INPUT_DIR):
        file_path = os.path.join(INPUT_DIR, filename)
        
        if not os.path.isfile(file_path):
            continue
            
        name, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        # We process key standards
        out_file = os.path.join(OUTPUT_DIR, f"{name}.html")
        if ext == '.pdf':
            process_pdf(file_path, out_file)
        elif ext == '.docx':
            process_docx(file_path, out_file)
        else:
            print(f"Omitiendo {filename}")

if __name__ == "__main__":
    main()
