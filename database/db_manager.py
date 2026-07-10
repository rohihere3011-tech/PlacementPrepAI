import sqlite3
import json
from datetime import datetime


def get_connection():
    conn = sqlite3.connect(
        "placementprep.db",
        check_same_thread=False
    )
    init_db(conn)
    return conn


def init_db(conn):
    """Creates the interviews table if it doesn't exist yet.
    Called every time a connection is opened so the app works
    even on a fresh/empty database file."""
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


# --------------------------
# Save a completed interview
# --------------------------

def save_interview(data):
    """Saves an evaluation result (as returned by evaluate_interview)
    into the interviews table."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO interviews (
            date, overall_score, technical, communication,
            problem_solving, confidence, strengths, weaknesses, suggestions
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M"),
        data.get("overall_score", 0),
        data.get("technical", 0),
        data.get("communication", 0),
        data.get("problem_solving", 0),
        data.get("confidence", 0),
        json.dumps(data.get("strengths", [])),
        json.dumps(data.get("weaknesses", [])),
        json.dumps(data.get("suggestions", [])),
    ))

    conn.commit()
    conn.close()


# --------------------------
# All Interviews (Analytics / History pages)
# --------------------------

def get_all_interviews():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, date, overall_score, technical, communication,
               problem_solving, confidence, strengths, weaknesses, suggestions
        FROM interviews
        ORDER BY id
    """)

    rows = cursor.fetchall()
    conn.close()

    result = []
    for r in rows:
        row = list(r)
        for idx in (7, 8, 9):
            try:
                row[idx] = json.loads(row[idx]) if row[idx] else []
            except (TypeError, json.JSONDecodeError):
                row[idx] = []
        result.append(tuple(row))

    return result


# --------------------------
# Dashboard Statistics
# --------------------------

def get_dashboard_stats():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            AVG(overall_score),
            MAX(overall_score)
        FROM interviews
    """)

    row = cursor.fetchone()

    conn.close()

    return {
        "count": row[0] or 0,
        "average": round(row[1] or 0),
        "best": row[2] or 0
    }


# --------------------------
# Recent Interviews
# --------------------------

def get_recent_interviews(limit=5):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            date,
            overall_score
        FROM interviews
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    conn.close()

    return rows


# --------------------------
# Progress Chart
# --------------------------

def get_progress():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT overall_score
        FROM interviews
        ORDER BY id
    """)

    rows = cursor.fetchall()

    conn.close()

    return [r[0] for r in rows]