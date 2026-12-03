
import docx
import sys
import os

def peek_docx(filename, chars=2000):
    print(f"\n{'='*20} {os.path.basename(filename)} {'='*20}")
    try:
        if not os.path.exists(filename):
            print(f"File not found: {filename}")
            return

        doc = docx.Document(filename)
        text = []
        for para in doc.paragraphs:
            if para.text.strip():
                text.append(para.text.strip())
        
        full_text = "\n".join(text)
        print(full_text[:chars])
        
        # Also print tables if any
        print(f"\n--- Tables ({len(doc.tables)}) ---")
        if doc.tables:
            table = doc.tables[0]
            for row in table.rows[:3]:
                print(" | ".join([cell.text.strip() for cell in row.cells]))
            print("...")
            
    except Exception as e:
        print(f"Error reading {filename}: {e}")

if __name__ == "__main__":
    base_path = r"C:\applications\ISO-27001-auditor-lider"
    files = [
        "05_27001LA_ES_QS_V12.1_20221111.docx",
        "06_27001LA_ES_QCk_V12.1_20221111.docx",
        "02_27001LA_ES_CS_V12.1_20221111.docx"
    ]
    
    for f in files:
        peek_docx(os.path.join(base_path, f))
