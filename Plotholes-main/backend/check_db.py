import sqlite3
import os

def check_db():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'instance', 'dev.db')
    print(f"Checking DB at {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT * FROM reports")
        rows = cursor.fetchall()
        print(f"Found {len(rows)} rows in reports table:")
        for row in rows:
            print(row)
    except Exception as e:
        print(f"Error querying reports: {e}")
        
    conn.close()

if __name__ == "__main__":
    check_db()
