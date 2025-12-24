import sqlite3
import os
from datetime import datetime

def seed_issues():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'instance', 'dev.db')
    print(f"Connecting to database at {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create street_issues table
    # Using quotes for column names to match the query style if we want, or just standard names.
    # The backend query uses "Column Name", so let's stick to that or change the query.
    # Changing the query is better. Let's make standard snake_case columns.
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS street_issues (
        unique_key TEXT PRIMARY KEY,
        complaint_type TEXT,
        descriptor TEXT,
        status TEXT,
        borough TEXT,
        latitude REAL,
        longitude REAL,
        created_date TEXT,
        incident_address TEXT,
        closed_date TEXT
    )
    ''')
    
    # Vijayawada coordinates: 16.5062, 80.6480
    issues = [
        ('1001', 'Pothole', 'Road Surface Issue', 'Open', 'Vijayawada', 16.5070, 80.6490, '2025-12-15', 'MG Road', ''),
        ('1002', 'Street Light', 'Light Out', 'Open', 'Vijayawada', 16.5050, 80.6470, '2025-12-16', 'Benz Circle', ''),
        ('1003', 'Pothole', 'Deep Pothole', 'Open', 'Vijayawada', 16.5090, 80.6510, '2025-12-17', 'Eluru Road', ''),
    ]
    
    print("Seeding street_issues...")
    for issue in issues:
        try:
            cursor.execute('''
            INSERT INTO street_issues (unique_key, complaint_type, descriptor, status, borough, latitude, longitude, created_date, incident_address, closed_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', issue)
        except sqlite3.IntegrityError:
            pass # already exists
        
    conn.commit()
    print(f"Added {len(issues)} issues.")
    conn.close()

if __name__ == '__main__':
    seed_issues()
