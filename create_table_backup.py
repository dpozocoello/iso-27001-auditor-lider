
import sys
import os
from sqlalchemy import text

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app, db

def backup_table():
    app = create_app('development')
    with app.app_context():
        # Drop if exists to be safe or just create? User said "generar un respaldo...". 
        # I'll drop if exists to ensure fresh backup.
        print("Dropping banco_preguntas_bk if exists...")
        db.session.execute(text("DROP TABLE IF EXISTS banco_preguntas_bk;"))
        
        print("Creating banco_preguntas_bk from banco_preguntas...")
        db.session.execute(text("CREATE TABLE banco_preguntas_bk AS TABLE banco_preguntas;"))
        
        # Verify count
        count_orig = db.session.execute(text("SELECT COUNT(*) FROM banco_preguntas")).scalar()
        count_bk = db.session.execute(text("SELECT COUNT(*) FROM banco_preguntas_bk")).scalar()
        
        print(f"Original count: {count_orig}")
        print(f"Backup count: {count_bk}")
        
        if count_orig == count_bk:
            print("SUCCESS: Backup created successfully.")
            db.session.commit()
        else:
            print("ERROR: Counts do not match!")
            db.session.rollback()

if __name__ == "__main__":
    backup_table()
