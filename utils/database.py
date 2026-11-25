import pymysql
from config import Config
import re

def get_db_connection():
    try:
        conn = pymysql.connect(
            host=Config.DB_SERVER,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME,
            cursorclass=pymysql.cursors.DictCursor
        )
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def fetch_all(query, params=()):
    conn = get_db_connection()
    if not conn: return []
    query = query.replace('?', '%s')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

def fetch_one(query, params=()):
    conn = get_db_connection()
    if not conn: return None
    query = query.replace('?', '%s')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchone()
    conn.close()
    return result

def execute_query(query, params=()):
    conn = get_db_connection()
    if not conn: return False
    query = query.replace('?', '%s')
    cursor = conn.cursor()
    try:
        cursor.execute(query, params)
        conn.commit()
        success = True
    except Exception as e:
        print(f"Query execution error: {e}")
        conn.rollback()
        success = False
    finally:
        conn.close()
    return success

def execute_insert(query, params=()):
    conn = get_db_connection()
    if not conn: return None
    
    # Remove OUTPUT INSERTED.column syntax which is SQL Server specific
    query = re.sub(r'OUTPUT\s+INSERTED\.[a-zA-Z0-9_]+\s*', '', query, flags=re.IGNORECASE)
    
    query = query.replace('?', '%s')
    cursor = conn.cursor()
    try:
        cursor.execute(query, params)
        conn.commit()
        inserted_id = cursor.lastrowid
        return inserted_id
    except Exception as e:
        print(f"Insert error: {e}")
        conn.rollback()
        return None
