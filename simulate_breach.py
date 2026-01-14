import sqlite3
from datetime import datetime, timedelta

def simulate_breach():
    conn = sqlite3.connect('workflow.db')
    
    # Calculate times for the past
    created_at = datetime.now() - timedelta(days=1) # Created yesterday
    deadline = created_at + timedelta(hours=4) # Deadline was yesterday + 4 hours
    
    # Insert a breached request
    conn.execute('''
        INSERT INTO requests (title, description, priority, status, created_at, sla_deadline)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', ('Legacy System Failure', 'This request was ignored for 24 hours!', 'High', 'Open', created_at, deadline))
    
    conn.commit()
    conn.close()
    print("Breached request inserted successfully.")

if __name__ == '__main__':
    simulate_breach()
