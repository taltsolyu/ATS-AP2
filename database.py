import os
import sqlite3
from pathlib import Path


def get_database_path() -> str:
    database_url = os.getenv("DATABASE_URL", "sqlite:///geekstore.db")
    if database_url.startswith("sqlite:///"):
        return database_url.replace("sqlite:///", "", 1)
    return database_url


def get_connection():
    db_path = get_database_path()
    Path(db_path).parent.mkdir(parents=True, exist_ok=True) if Path(db_path).parent != Path('.') else None
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn=None):
    should_close = conn is None
    conn = conn or get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL
        )
    """)

    total = conn.execute("SELECT COUNT(*) AS total FROM produtos").fetchone()["total"]
    if total == 0:
        conn.executemany(
            "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
            [
                ("Teclado Mecânico", 250.00, 10),
                ("Mouse Gamer", 150.00, 5),
                ("Caneca Geek", 45.00, 0),
            ],
        )

    conn.commit()

    if should_close:
        conn.close()
