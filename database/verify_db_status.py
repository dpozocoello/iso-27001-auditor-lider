import psycopg2
import os

# Configuration
DB_HOST = "localhost"
DB_USER = "postgres"
DB_PASS = "root123"
DB_PORT = "5432"
DB_NAME = "iso27001_certification"

def safe_print(msg):
    try:
        print(msg)
    except Exception:
        pass

def verify_database():
    print(f"Connecting to {DB_NAME} on {DB_HOST}...")
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT,
            dbname=DB_NAME
        )
    except Exception as e:
        print(f"Error connecting: {e}")
        return

    cur = conn.cursor()

    # 1. List Tables
    print("\n--- Tables in Database ---")
    cur.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        ORDER BY table_name;
    """)
    tables = cur.fetchall()
    
    if not tables:
        print("No tables found in public schema.")
    else:
        for t in tables:
            table_name = t[0]
            # Count rows
            try:
                cur.execute(f"SELECT COUNT(*) FROM {table_name}")
                count = cur.fetchone()[0]
                print(f"Table: {table_name:<25} | Rows: {count}")
            except Exception as e:
                print(f"Table: {table_name:<25} | Error counting rows: {e}")
                conn.rollback()

    # 2. Check Questions Sample
    print("\n--- Sample Questions (First 3) ---")
    try:
        cur.execute("SELECT numero_pregunta, dominio, pregunta FROM banco_preguntas ORDER BY numero_pregunta LIMIT 3")
        rows = cur.fetchall()
        for r in rows:
            print(f"#{r[0]} [{r[1]}]: {r[2][:50]}...")
    except Exception as e:
        print(f"Error reading questions: {e}")
        conn.rollback()

    # 3. Check Users
    print("\n--- Users Check ---")
    try:
        cur.execute("SELECT id_usuario, nombre_completo, email FROM usuarios LIMIT 5")
        rows = cur.fetchall()
        for r in rows:
            print(f"ID: {r[0]} | Name: {r[1]} | Email: {r[2]}")
    except Exception as e:
        print(f"Error reading users: {e}")

    conn.close()

if __name__ == "__main__":
    verify_database()
