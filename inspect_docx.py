
from docx import Document
import os

def read_docx(file_path):
    print(f"Reading {file_path}")
    try:
        doc = Document(file_path)
        full_text = []
        for para in doc.paragraphs:
            if para.text.strip():
                full_text.append(para.text)
        return "\n".join(full_text)
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return ""

base_path = r"C:\applications\ISO-27001-auditor-lider\27001\27001"
quiz_file = os.path.join(base_path, "05_27001LA_Quizzes Worksheet_V14.0_ES.DOCX")
key_file = os.path.join(base_path, "06_27001LA_Quizzes Correction Key_V14.0_ES.DOCX")

print("--- QUIZ CONTENT (First 1000 chars) ---")
quiz_content = read_docx(quiz_file)
print(quiz_content[:1000])

print("\n--- KEY CONTENT (First 1000 chars) ---")
key_content = read_docx(key_file)
print(key_content[:1000])
