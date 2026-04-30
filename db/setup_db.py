"""
setup_db.py
Run this FIRST to create and seed internship.db
Usage: python db/setup_db.py
"""

import sqlite3
import os

# DB is created one level up from db/ folder
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "internship.db")

def setup():
    conn = sqlite3.connect(DB_PATH)
    cur  = conn.cursor()

    cur.executescript("""
        DROP TABLE IF EXISTS applications;
        DROP TABLE IF EXISTS internships;
        DROP TABLE IF EXISTS students;

        CREATE TABLE students (
            student_id   TEXT PRIMARY KEY,
            name         TEXT NOT NULL,
            email        TEXT NOT NULL,
            has_resume   INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE internships (
            internship_id TEXT PRIMARY KEY,
            title         TEXT NOT NULL,
            company       TEXT NOT NULL,
            start_date    TEXT NOT NULL,
            end_date      TEXT NOT NULL
        );

        CREATE TABLE applications (
            app_id        INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id    TEXT NOT NULL,
            internship_id TEXT NOT NULL,
            cover_letter  TEXT,
            status        TEXT DEFAULT 'Pending',
            applied_on    TEXT NOT NULL,
            UNIQUE(student_id, internship_id)
        );
    """)

    # Seed students
    students = [
        ("S001", "Sofia Abidi",       "sofia@vjti.ac.in",   1),
        ("S002", "No Resume Student", "noCV@vjti.ac.in",    0),
        ("S003", "Cover Test",        "cover@vjti.ac.in",   1),
        ("S004", "Count Tester",      "count@vjti.ac.in",   1),
    ]
    cur.executemany("INSERT INTO students VALUES (?,?,?,?)", students)

    # Seed internships
    internships = [
        ("I001",  "Software Intern",   "TechCorp",   "2026-06-01", "2026-08-30"),
        ("IBVA1", "BVA Start Intern",  "BVACorp",    "2026-06-01", "2026-08-30"),
        ("IBVA2", "BVA End Intern",    "BVACorp",    "2026-06-01", "2026-08-30"),
        ("I002",  "Intern Role 2",     "OtherCorp",  "2026-06-01", "2026-08-30"),
        ("I003",  "Intern Role 3",     "OtherCorp",  "2026-06-01", "2026-08-30"),
        ("I004",  "Intern Role 4",     "OtherCorp",  "2026-06-01", "2026-08-30"),
        ("I005",  "Intern Role 5",     "OtherCorp",  "2026-06-01", "2026-08-30"),
        ("I006",  "Intern Role 6",     "OtherCorp",  "2026-06-01", "2026-08-30"),
        ("I007",  "Extra Intern",      "Corp7",      "2026-06-01", "2026-08-30"),
    ]
    cur.executemany("INSERT INTO internships VALUES (?,?,?,?,?)", internships)

    conn.commit()
    conn.close()
    print(f"✅ Database created and seeded at: {os.path.abspath(DB_PATH)}")

if __name__ == "__main__":
    setup()