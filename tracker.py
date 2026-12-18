import sqlite3
from datetime import date

DB_PATH = "tracker.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY,
    company TEXT NOT NULL,
    role TEXT NOT NULL,
    url TEXT,
    date_applied TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'applied',
    notes TEXT
);
"""


def get_connection(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute(SCHEMA)
    return conn


def add_application(company, role, url=None, date_applied=None, status="applied", notes=None, db_path = DB_PATH):
    """Insert a new application and return its id."""
    if date_applied is None:
        date_applied = date.today().isoformat()
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO applications (company, role, url, date_applied, status, notes) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (company, role, url, date_applied, status, notes),
        )
        return cur.lastrowid


def list_applications(db_path = DB_PATH):
    """Return all applications, newest first."""
    with get_connection(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM applications ORDER BY date_applied DESC, id DESC"
        ).fetchall()
    return [dict(row) for row in rows]



def update_status(app_id, status, db_path=DB_PATH):
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "UPDATE applications SET status = ? WHERE id = ?",
            (status, app_id)
        )
        return cur.rowcount > 0