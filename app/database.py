import sqlite3
import os
from datetime import datetime

DB_NAME = "campus_faq.db"


def get_db_path():
    """Get the absolute path for the database file."""
    return os.path.join(os.path.dirname(__file__), "..", DB_NAME)


def init_db():
    """Initialize the SQLite database and create the faq table if it doesn't exist."""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS faq (
            faq_id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            category TEXT NOT NULL,
            last_updated DATE NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def add_faq(question, answer, category):
    """Add a new FAQ entry to the database."""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    last_updated = datetime.now().strftime("%Y-%m-%d")
    cursor.execute(
        "INSERT INTO faq (question, answer, category, last_updated) VALUES (?, ?, ?, ?)",
        (question, answer, category, last_updated),
    )
    conn.commit()
    conn.close()


def get_all_faqs(category=None):
    """Retrieve all FAQs, optionally filtered by category."""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    if category:
        cursor.execute("SELECT question, answer, category FROM faq WHERE category = ?", (category,))
    else:
        cursor.execute("SELECT question, answer, category FROM faq")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_faqs_by_keyword(keyword):
    """Retrieve FAQs matching a keyword in the question."""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT question, answer, category FROM faq WHERE question LIKE ?",
        (f"%{keyword}%",),
    )
    rows = cursor.fetchall()
    conn.close()
    return rows