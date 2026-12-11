"""Data-access layer: the only module that holds SQL or touches the SQLite file.

Layer rule (ADR-001): app.py -> service.py -> storage.py -> SQLite.
Callers receive plain dicts, never cursors or connections. Every write runs
inside one transaction; an exception rolls it back.
"""
import sqlite3
from pathlib import Path

from flask import current_app, g

_ASSIGNMENT_SELECT = (
    "SELECT a.*, c.name AS course_name, c.code AS course_code FROM assignments a "
    "JOIN courses c ON c.id = a.course_id"
)
_ASSIGNMENT_COLUMNS = "course_id = ?, title = ?, description = ?, due_date = ?, due_time = ?, task_type = ?"


def database():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"], timeout=5)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def initialize(app):
    path = Path(app.config["DATABASE"])
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as connection:
        connection.executescript(
            (Path(__file__).resolve().parents[1] / "data/schema.sql").read_text()
        )

    @app.teardown_appcontext
    def close_database(_error):
        connection = g.pop("db", None)
        if connection is not None:
            connection.close()


def _one(sql, params=()):
    row = database().execute(sql, params).fetchone()
    return None if row is None else dict(row)


def _write(sql, params):
    db = database()
    with db:
        return db.execute(sql, params).lastrowid


# Health ---------------------------------------------------------------------

def check():
    """Raise sqlite3.DatabaseError when the store cannot be read."""
    database().execute("SELECT count(*) FROM users").fetchone()


# Courses --------------------------------------------------------------------

def find_course(identifier):
    return _one("SELECT * FROM courses WHERE id = ?", (identifier,))


def list_courses():
    rows = database().execute("SELECT * FROM courses ORDER BY name COLLATE NOCASE, id").fetchall()
    return [dict(row) for row in rows]


def insert_course(name, code):
    return _write("INSERT INTO courses(name, code) VALUES (?, ?)", (name, code))


def update_course(identifier, name, code):
    _write("UPDATE courses SET name = ?, code = ? WHERE id = ?", (name, code, identifier))


def delete_course_if_empty(identifier):
    """Delete the course atomically. Return False, and change nothing, if it still has assignments."""
    db = database()
    with db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM assignments WHERE course_id = ? LIMIT 1", (identifier,)).fetchone():
            return False
        db.execute("DELETE FROM courses WHERE id = ?", (identifier,))
    return True


# Assignments ----------------------------------------------------------------

def find_assignment(identifier):
    """Return the assignment joined with its course name/code, or None."""
    return _one(_ASSIGNMENT_SELECT + " WHERE a.id = ?", (identifier,))


def list_assignments():
    return [dict(row) for row in database().execute(_ASSIGNMENT_SELECT).fetchall()]


def insert_assignment(course_id, title, description, due_date, due_time, task_type):
    return _write(
        "INSERT INTO assignments(course_id, title, description, due_date, due_time, task_type) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (course_id, title, description, due_date, due_time, task_type),
    )


def update_assignment(identifier, course_id, title, description, due_date, due_time, task_type):
    _write(f"UPDATE assignments SET {_ASSIGNMENT_COLUMNS} WHERE id = ?",
           (course_id, title, description, due_date, due_time, task_type, identifier))


def set_assignment_status(identifier, status):
    _write("UPDATE assignments SET status = ? WHERE id = ?", (status, identifier))


def delete_assignment(identifier):
    _write("DELETE FROM assignments WHERE id = ?", (identifier,))
