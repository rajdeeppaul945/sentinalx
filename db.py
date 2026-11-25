import mysql.connector
from config import Config

def get_connection():
    try:
        conn = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE
        )
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        raise

def execute_query(sql, params=None):
    conn = get_connection()
    try:
        cursor = conn.cursor(dictionary=True)
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        results = cursor.fetchall()
        return results
    finally:
        conn.close()

def execute_non_query(sql, params=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        conn.commit()
        return cursor.rowcount
    finally:
        conn.close()

def execute_scalar(sql, params=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        
        if sql.strip().upper().startswith("INSERT"):
            conn.commit()
            return cursor.lastrowid
            
        result = cursor.fetchone()
        return result[0] if result else None
    finally:
        conn.close()
