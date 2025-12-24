import sqlite3
import os

def check_tables():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'instance', 'dev.db')
    print(f"Checking DB at {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables found:", [t[0] for t in tables])
    
    conn.close()

if __name__ == "__main__":
    check_tables()
