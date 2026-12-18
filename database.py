
import sqlite3

DB_NAME = "phishguard.db"


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS scan_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_scan(url, risk_score, risk_level):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            INSERT INTO scan_history (url, risk_score, risk_level)
            VALUES (?, ?, ?)
        """, (url, risk_score, risk_level))


def get_history():
    with sqlite3.connect(DB_NAME) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT * FROM scan_history
            ORDER BY id DESC
        """).fetchall()
        return [dict(row) for row in rows]
