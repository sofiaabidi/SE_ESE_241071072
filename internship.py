"""
internship.py
BCE Architecture — Apply for Internship
Entity | Control | Boundary
Tech: Python + SQLite
"""

import sqlite3
from datetime import datetime

DB_PATH = "internship.db"
MAX_APPLICATIONS = 5


# ─────────────────────────────────────────────
# ENTITY LAYER
# ─────────────────────────────────────────────

class StudentEntity:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def get(self, student_id):
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM students WHERE student_id=?", (student_id,))
            row = cur.fetchone()
        if row:
            return {"student_id": row[0], "name": row[1],
                    "email": row[2], "has_resume": row[3]}
        return None

    def application_count(self, student_id):
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT COUNT(*) FROM applications WHERE student_id=?",
                (student_id,))
            return cur.fetchone()[0]

    def already_applied(self, student_id, internship_id):
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT 1 FROM applications "
                "WHERE student_id=? AND internship_id=?",
                (student_id, internship_id))
            return cur.fetchone() is not None


class InternshipEntity:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def get(self, internship_id):
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM internships WHERE internship_id=?",
                (internship_id,))
            row = cur.fetchone()
        if row:
            return {"internship_id": row[0], "title": row[1],
                    "company": row[2], "start_date": row[3], "end_date": row[4]}
        return None


class ApplicationEntity:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def save(self, student_id, internship_id, cover_letter, applied_on):
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """INSERT INTO applications
                   (student_id, internship_id, cover_letter, status, applied_on)
                   VALUES (?,?,?,'Pending',?)""",
                (student_id, internship_id, cover_letter, applied_on))
            return cur.lastrowid


# ─────────────────────────────────────────────
# CONTROL LAYER
# ─────────────────────────────────────────────

class ApplicationController:
    def __init__(self, db_path=DB_PATH):
        self.student_e     = StudentEntity(db_path)
        self.internship_e  = InternshipEntity(db_path)
        self.application_e = ApplicationEntity(db_path)

    def apply(self, student_id, internship_id, cover_letter, apply_date_str):
        """
        Returns (success: bool, message: str)
        Validates: student, resume, internship, date range,
                   application count, duplicate, cover letter.
        """
        # 1. Student exists?
        student = self.student_e.get(student_id)
        if not student:
            return False, "ERROR: Student not found."

        # 2. Resume uploaded?
        if not student["has_resume"]:
            return False, "ERROR: Complete your profile — resume is missing."

        # 3. Internship exists?
        internship = self.internship_e.get(internship_id)
        if not internship:
            return False, "ERROR: Internship not found."

        # 4. Date format valid?
        try:
            apply_date = datetime.strptime(apply_date_str, "%Y-%m-%d").date()
        except ValueError:
            return False, "ERROR: Invalid date format. Use YYYY-MM-DD."

        # 5. Date range check (BVA)
        start = datetime.strptime(internship["start_date"], "%Y-%m-%d").date()
        end   = datetime.strptime(internship["end_date"],   "%Y-%m-%d").date()
        if apply_date < start:
            return False, "ERROR: Internship not yet open for applications."
        if apply_date > end:
            return False, "ERROR: Application deadline has passed."

        # 6. Application count (ECP: valid ≤5, invalid >5)
        count = self.student_e.application_count(student_id)
        # After: count = self.student_e.application_count(student_id)
        print(f"[WB-DEBUG] Current application count for {student_id}: {count}")
        if count >= MAX_APPLICATIONS:
            return False, f"ERROR: Max {MAX_APPLICATIONS} applications allowed."

        # 7. Duplicate check
        if self.student_e.already_applied(student_id, internship_id):
            return False, "ERROR: You have already applied for this internship."

        # 8. Cover letter empty?
        if not cover_letter or cover_letter.strip() == "":
            return False, "ERROR: Cover letter cannot be empty."

        # Save
        app_id = self.application_e.save(
            student_id, internship_id, cover_letter, apply_date_str)
        return True, f"SUCCESS: Application #{app_id} submitted! Status: Pending."


# ─────────────────────────────────────────────
# BOUNDARY LAYER
# ─────────────────────────────────────────────

class ApplicationUI:
    """Simulates UI boundary — web form submit in real system."""

    def __init__(self, db_path=DB_PATH):
        self.controller = ApplicationController(db_path)

    def submit(self, student_id, internship_id, cover_letter, apply_date):
        success, message = self.controller.apply(
            student_id, internship_id, cover_letter, apply_date)
        return success, message


# ─────────────────────────────────────────────
# MANUAL DEMO (optional)
# ─────────────────────────────────────────────

if __name__ == "__main__":
    ui = ApplicationUI()
    success, msg = ui.submit("S001", "I001", "I am very interested.", "2026-06-15")
    print(msg)