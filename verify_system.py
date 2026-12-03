
import sys
import os
from sqlalchemy import text

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db
from app.models import BancoPregunta

def verify():
    app = create_app('development')
    with app.app_context():
        # Check Question Bank
        count = db.session.query(BancoPregunta).count()
        print(f"Total Questions: {count}")
        if count < 3000:
            print("FAIL: < 3000 questions")
        else:
            print("PASS: >= 3000 questions")
            
        # Check Backup
        try:
            bk_count = db.session.execute(text("SELECT COUNT(*) FROM banco_preguntas_bk")).scalar()
            print(f"Backup Count: {bk_count}")
        except Exception as e:
            print(f"FAIL: Backup table missing? {e}")
            
        # Check for duplicates
        dupes = db.session.execute(text("""
            SELECT pregunta, COUNT(*) 
            FROM banco_preguntas 
            GROUP BY pregunta 
            HAVING COUNT(*) > 1
        """)).fetchall()
        
        if dupes:
            print(f"FAIL: Found {len(dupes)} duplicate questions!")
        else:
            print("PASS: No duplicates found.")

if __name__ == "__main__":
    verify()
