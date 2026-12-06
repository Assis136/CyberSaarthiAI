import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "cybersaarthi.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_evidence_vault():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS evidence_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                case_title TEXT NOT NULL,
                evidence_type TEXT NOT NULL,
                evidence_reference TEXT NOT NULL,
                notes TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_evidence(case_title, evidence_type, evidence_reference, notes=""):
    case_title = case_title.strip()
    evidence_type = evidence_type.strip()
    evidence_reference = evidence_reference.strip()
    notes = notes.strip()

    if not case_title or not evidence_type or not evidence_reference:
        raise ValueError("Please complete all required evidence fields.")

    if len(case_title) > 150:
        raise ValueError("Case title is too long.")

    if len(evidence_reference) > 500:
        raise ValueError("Evidence reference is too long.")

    if len(notes) > 2000:
        raise ValueError("Evidence notes are too long.")

    with get_connection() as connection:
        cursor = connection.execute("""
            INSERT INTO evidence_records (
                case_title,
                evidence_type,
                evidence_reference,
                notes
            )
            VALUES (?, ?, ?, ?)
        """, (
            case_title,
            evidence_type,
            evidence_reference,
            notes
        ))

        return cursor.lastrowid


def get_evidence_records():
    with get_connection() as connection:
        return connection.execute("""
            SELECT * FROM evidence_records
            ORDER BY created_at DESC
        """).fetchall()