import sqlite3
from pathlib import Path

DB_PATH=Path(__file__).resolve().parent / "tasks.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_db():

     with get_connection() as conn:

          conn.execute(
               """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                status TEXT DEFAULT 'pending'
            )
        """
          )
          conn.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL
            )
        """)

          