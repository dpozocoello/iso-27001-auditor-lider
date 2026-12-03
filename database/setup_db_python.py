import os
import time
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import sys

# User-provided configuration
DB_HOST = "localhost"
DB_USER = "postgres"
DB_PASS = "root123" 
DB_NAME = "iso27001_certification"

SCRIPTS_DIR = os.path.join(os.path.dirname(__file__))
SCRIPTS = [
    "01_create_database.sql",
    "02_create_schema.sql",
    "03_insert_preguntas.sql",
    "04_funciones_evaluacion.sql",
    "05_datos_ejemplo.sql",
    "06_migracion_web.sql"
]

def safe_print(msg):
    try:
        print(msg)
    except Exception:
        try:
            print(msg.encode('ascii', 'replace').decode('ascii'))
        except:
            pass

def get_connection(db_name=None, port="5432"):
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASS,
            port=port,
            dbname=db_name if db_name else "postgres",
            client_encoding='UTF8',
            connect_timeout=5
        )
        return conn
    except Exception as e:
        safe_print(f"Error connecting to {DB_HOST}:{port}: {str(e)[:100]}")
        return None

def clean_sql(sql_content):
    lines = sql_content.splitlines()
    cleaned_lines = []
    for line in lines:
        if line.strip().startswith('\\'):
            safe_print(f"Skipping psql command: {line.strip()}")
            continue
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines)

def execute_script(conn, filename):
    safe_print(f"Executing {filename}...")
    filepath = os.path.join(SCRIPTS_DIR, filename)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
         with open(filepath, 'r', encoding='latin-1') as f:
            content = f.read()
            
    sql = clean_sql(content)
    
    try:
        cur = conn.cursor()
        cur.execute(sql)
        conn.commit()
        cur.close()
        safe_print(f"Successfully executed {filename}")
        return True
    except Exception as e:
        conn.rollback()
        safe_print(f"Error executing {filename}: {str(e)[:200]}")
        return False

def create_database_if_not_exists(port):
    conn = get_connection("postgres", port)
    if not conn:
        safe_print(f"Could not connect to postgres on port {port}")
        return False
    
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cur = conn.cursor()
    
    # Check if database exists
    cur.execute(f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = '{DB_NAME}'")
    exists = cur.fetchone()
    
    if not exists:
        safe_print(f"Creating database {DB_NAME}...")
        try:
            cur.execute(f"CREATE DATABASE {DB_NAME}")
            safe_print("Database created successfully.")
        except Exception as e:
            safe_print(f"Error creating database: {str(e)[:100]}")
            cur.close()
            conn.close()
            return False
    else:
        safe_print(f"Database {DB_NAME} already exists.")
        
    cur.close()
    conn.close()
    return True

def main():
    safe_print(f"Starting database setup on {DB_HOST} with password '{DB_PASS}'...")
    
    port = "5432"
    
    # 1. Create Database
    if not create_database_if_not_exists(port):
        safe_print("Failed to ensure database exists on port 5432.")
        return

    # 2. Execute other scripts
    safe_print(f"Connecting to {DB_NAME}...")
    conn = get_connection(DB_NAME, port)
    if not conn:
        safe_print(f"Could not connect to {DB_NAME}")
        return

    for script in SCRIPTS:
        if script == "01_create_database.sql":
            continue 
            
        if not execute_script(conn, script):
            safe_print(f"Aborting due to error in {script}")
            break
            
    conn.close()
    safe_print("Database setup completed.")
    
    # Save successful config
    with open("db_config_success.txt", "w") as f:
        f.write(f"DB_HOST={DB_HOST}\nDB_PORT={port}\nDB_USER={DB_USER}\nDB_PASSWORD={DB_PASS}\n")

if __name__ == "__main__":
    main()
