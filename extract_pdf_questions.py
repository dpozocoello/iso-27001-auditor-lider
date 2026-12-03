
import sys
import os
import re

# We need a PDF library. 'fpdf2' is for writing. For reading, we usually use 'pypdf' or similar.
# Since we might not have pypdf installed, we'll try to use a regex extraction if it's text-based, or check imports.
# Let's check if we can import pypdf or pdfminer. If not, we might need to install it.
# The user environment has 'fpdf2' which is for creation.
# We will try to install 'pypdf' localy to the venv if needed, but we don't have internet access necessarily?
# Let's try to assume we can use a simple python script. If pypdf is missing, we fail.

try:
    from pypdf import PdfReader
except ImportError:
    print("pypdf not found. Trying to install...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pypdf"])
    from pypdf import PdfReader

def extract_text(pdf_path):
    print(f"Extracting from: {pdf_path}")
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

if __name__ == "__main__":
    target_pdf = r"C:\applications\ISO-27001-auditor-lider\27001\27001\EXAMEN ISO 27001.pdf"
    try:
        content = extract_text(target_pdf)
        print(f"Extracted {len(content)} characters.")
        
        # Save to a temp file for analysis
        with open("extracted_exam_content.txt", "w", encoding="utf-8") as f:
            f.write(content)
            
        print("Content saved to extracted_exam_content.txt")
        # Print first 500 chars to verify
        print(content[:500])
        
    except Exception as e:
        print(f"Error: {e}")
