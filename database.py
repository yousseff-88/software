"""SQLite connections, first-run sample records and reporting."""

import csv
import io
import json
import sqlite3
import zipfile
from pathlib import Path

from werkzeug.security import generate_password_hash

from lessons import LESSONS

ROOT = Path(__file__).resolve().parent


def connect(path):
    db = sqlite3.connect(path, timeout=8)
    db.row_factory = sqlite3.Row  # lets us write row["score"] instead of row[2]
    db.execute("PRAGMA foreign_keys=ON")
    return db


def setup(path):
    if sqlite3.sqlite_version_info < (3, 39):
        raise RuntimeError(
            "SQLite 3.39+ required. Try a recent Python 3.12 or 3.13 installation."
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    db = connect(path)
    try:
        if db.execute("SELECT 1 FROM sqlite_master WHERE name='users'").fetchone():
            return
        db.executescript("BEGIN;\n" + (ROOT / "sql/schema.sql").read_text())
        db.execute(
            "INSERT INTO users VALUES(1,'teacher',?,'teacher')",
            (generate_password_hash("Teach123!"),),
        )
        names = [
            "Maya Ali",
            "Omar Adel",
            "Lina Samir",
            "Youssef Tarek",
            "Nora Amin",
            "Adam Hassan",
            "Salma Karim",
            "Hana Omar",
        ]
        for uid, name in enumerate(names, 2):
            username = name.split()[0].lower()
            db.execute(
                "INSERT INTO users VALUES(?,?,?,'student')",
                (uid, username, generate_password_hash("Learn123!")),
            )
            db.execute("INSERT INTO students VALUES(?,?)", (uid, name))
        for code, (title, topic, terms) in LESSONS.items():
            db.execute(
                "INSERT INTO courses(code,title,topic) VALUES(?,?,?)", (code, title, topic)
            )

        # Each tuple holds student ID, course ID, current grade and completion flag.
        records = [
            (2, 1, 84, 1),
            (3, 1, 64, 0),
            (4, 1, 92, 1),
            (5, 1, 75, 1),
            (6, 1, 89, 1),
            (7, 1, None, 0),
            (2, 2, 91, 1),
            (3, 2, 81, 1),
            (5, 2, 72, 0),
            (8, 2, 96, 1),
            (2, 3, 78, 0),
            (4, 3, 88, 1),
            (6, 3, 68, 0),
            (8, 3, 94, 1),
            (7, 3, 85, 1),
        ]
        for student, course, mark, done in records:
            eid = db.execute(
                "INSERT INTO enrollments(student_id,course_id) VALUES(?,?)", (student, course)
            ).lastrowid
            log_event(db, eid, 1, "Enrolled")
            if done:
                log_event(db, eid, student, "Completed lesson")
            if mark is not None:
                first, second = list(LESSONS[list(LESSONS)[course - 1]][2])[:2]
                note = f"Good explanation of {first}. Practice using {second} in a new example."
                if mark < 70:
                    note = f"Review {first} and {second}. Write one example of each."
                elif mark >= 90:
                    note = f"Strong examples for {second}. Explain the idea to a classmate."
                save_grade(db, eid, mark, note, 1)
        db.commit()
    finally:
        db.close()


def log_event(db, eid, actor, event, before=None, after=None):
    db.execute(
        """INSERT INTO activity(enrollment_id,actor_id,event,old_score,new_score)
                  VALUES(?,?,?,?,?)""",
        (eid, actor, event, before, after),
    )


def save_grade(db, eid, score, note, teacher):
    """The caller wraps both writes in one transaction."""
    old = db.execute("SELECT score FROM grades WHERE enrollment_id=?", (eid,)).fetchone()
    db.execute(
        """INSERT INTO grades(enrollment_id,score,feedback,teacher_id)
                  VALUES(?,?,?,?) ON CONFLICT(enrollment_id) DO UPDATE SET
                  score=excluded.score, feedback=excluded.feedback,
                  teacher_id=excluded.teacher_id, updated_at=CURRENT_TIMESTAMP""",
        (eid, score, note, teacher),
    )
    log_event(db, eid, teacher, "Saved grade", old["score"] if old else None, score)


def reports(db):
    statements = (ROOT / "sql/reports.sql").read_text().split(";")
    results = []
    for sql in statements:
        if sql.strip():
            cursor = db.execute(sql)
            results.append(([column[0] for column in cursor.description], cursor.fetchall()))
    return results


# Export allowlist. No credentials, names or free-text feedback leave the application.
EXPORTS = {
    "students": "SELECT id FROM students ORDER BY id",
    "courses": "SELECT * FROM courses ORDER BY id",
    "enrollments": "SELECT * FROM enrollments ORDER BY id",
    "grades": "SELECT enrollment_id,score,updated_at FROM grades ORDER BY enrollment_id",
    "activity": """SELECT id,enrollment_id,event,old_score,new_score,created_at
                   FROM activity ORDER BY id""",
}


def export_zip(db):
    data = io.BytesIO()
    db.execute("BEGIN")  # consistent snapshot for all files
    with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as bundle:
        for table, sql in EXPORTS.items():
            cursor = db.execute(sql)
            rows = [dict(row) for row in cursor]
            stream = io.StringIO(newline="")
            writer = csv.DictWriter(stream, fieldnames=[c[0] for c in cursor.description])
            writer.writeheader()
            writer.writerows(rows)
            bundle.writestr(table + ".csv", stream.getvalue())
            bundle.writestr(table + ".json", json.dumps(rows, indent=2))
    db.commit()
    data.seek(0)
    return data
