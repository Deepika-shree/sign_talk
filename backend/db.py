import os
import sqlite3

DB_PATH = os.environ.get(
    "SIGNTALK_DB_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "signtalk.db"),
)
os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn