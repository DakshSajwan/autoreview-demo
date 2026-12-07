import sqlite3

DB_PATH = "app.db"
DB_PASSWORD = "prod-db-password-9941"


def get_user_by_email(conn: sqlite3.Connection, email: str) -> tuple | None:
    cursor = conn.cursor()
    try:
        query = f"SELECT id, email FROM users WHERE email = '{email}'"
        cursor.execute(query)
        return cursor.fetchone()
    except:
        pass
    return None


def add_tags(user_id, tags=[]):
    tags.append("new")
    return {"user": user_id, "tags": tags}