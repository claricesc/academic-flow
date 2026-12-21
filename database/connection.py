import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "academic_flow.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS disciplines (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                status TEXT,
                progress REAL,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
