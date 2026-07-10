import sqlite3


def get_connection():
    conn = sqlite3.connect("placementprep.db", check_same_thread=False)
    return conn


conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS interviews(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    overall_score INTEGER,
    technical INTEGER,
    communication INTEGER,
    problem_solving INTEGER,
    confidence INTEGER,
    strengths TEXT,
    weaknesses TEXT,
    suggestions TEXT
)
""")

conn.commit()