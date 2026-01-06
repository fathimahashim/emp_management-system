import sqlite3
import os

DB_PATH = os.path.join("database", "ems.db")

def get_connection():
    os.makedirs("database", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    return conn
