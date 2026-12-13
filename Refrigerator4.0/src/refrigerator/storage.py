import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[2] / "refrigerator.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                expires_at TEXT
            )
            """
        )
        conn.commit()