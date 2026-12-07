import sqlite3

DB_PATH = "app.db"


def get_user_by_email(conn: sqlite3.Connection, email: str) -> tuple | None:
    cursor = conn.cursor()
    cursor.execute("SELECT id, email FROM users WHERE email = ?", (email,))
    return cursor.fetchone()