
import pypdf
import os

pdf_path = r"C:\applications\ISO-27001-auditor-lider\27001\27001\EXAMEN ISO 27001.pdf"

print(f"Analizando: {pdf_path}")

try:
    reader = pypdf.PdfReader(pdf_path)
    print(f"Total paginas: {len(reader.pages)}")
    
    # Extraer texto de las primeras 5 paginas para ver el formato
    for i in range(min(5, len(reader.pages))):
        print(f"\n--- Pagina {i+1} ---\n")
        print(reader.pages[i].extract_text())
        print("\n-------------------\n")
        
except Exception as e:
    print(f"Error: {e}")
