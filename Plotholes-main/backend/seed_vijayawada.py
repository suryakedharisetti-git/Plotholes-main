import sqlite3
import os
from datetime import datetime

def seed_data():
    # Path to the database file
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'instance', 'dev.db')
    
    # If instance folder doesn't exist, check root
    if not os.path.exists(db_path):
        db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dev.db')
        
    print(f"Connecting to database at {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create reports table if it doesn't exist
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        image_url TEXT,
        lat REAL,
        lng REAL,
        severity TEXT,
        confidence REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Clear existing reports to avoid duplicates if run multiple times (optional, but good for clean state)
    # cursor.execute('DELETE FROM reports')
    
    # Vijayawada coordinates: 16.5062, 80.6480
    # Add some dummy reports around this area
    reports = [
        ('https://upload.wikimedia.org/wikipedia/commons/thumb/3/35/Pothole.jpg/1200px-Pothole.jpg', 16.5062, 80.6480, 'high', 0.95),
        ('https://upload.wikimedia.org/wikipedia/commons/thumb/3/35/Pothole.jpg/1200px-Pothole.jpg', 16.5080, 80.6500, 'medium', 0.85),
        ('https://upload.wikimedia.org/wikipedia/commons/thumb/3/35/Pothole.jpg/1200px-Pothole.jpg', 16.5040, 80.6460, 'critical', 0.98),
        ('https://upload.wikimedia.org/wikipedia/commons/thumb/3/35/Pothole.jpg/1200px-Pothole.jpg', 16.5100, 80.6450, 'low', 0.60),
        ('https://upload.wikimedia.org/wikipedia/commons/thumb/3/35/Pothole.jpg/1200px-Pothole.jpg', 16.5020, 80.6520, 'medium', 0.75),
    ]
    
    print("Seeding reports...")
    for img, lat, lng, sev, conf in reports:
        cursor.execute('''
        INSERT INTO reports (image_url, lat, lng, severity, confidence, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', (img, lat, lng, sev, conf, datetime.now()))
        
    conn.commit()
    print(f"Added {len(reports)} reports.")
    
    # Verify
    cursor.execute('SELECT count(*) FROM reports')
    count = cursor.fetchone()[0]
    print(f"Total reports in DB: {count}")
    
    conn.close()

if __name__ == '__main__':
    seed_data()
