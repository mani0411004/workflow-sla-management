import sqlite3

def get_db_connection():
    """Establishes a connection to the database."""
    conn = sqlite3.connect('workflow.db')
    conn.row_factory = sqlite3.Row # Allows accessing columns by name
    return conn
