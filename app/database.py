import sqlite3

DB_NAME = "books.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            original_price INTEGER NOT NULL,
            discount_price INTEGER NOT NULL,
            stock INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()